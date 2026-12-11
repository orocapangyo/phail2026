"""Streaming groupwise weight-only mixed precision for the pinned OpenPI JAX model."""
import gc
import json
import math
from pathlib import Path

import jax
import jax.numpy as jnp
import ml_dtypes
import numpy as np
import tensorstore as ts
from flax.core.scope import Scope
from flax.traverse_util import unflatten_dict
from openpi.models import model as model_api


def install():
    selected = {}
    original_param = Scope.param
    suffix = '_h3_scale'

    def scaled_param(self, name, *args, **kwargs):
        weight = original_param(self, name, *args, **kwargs)
        path = tuple(self.path) + (name,)
        candidates = [k for k in selected if k[-len(path):] == path]
        if not candidates:
            return weight
        if len(candidates) != 1:
            raise ValueError(f'Ambiguous checkpoint weight for {path}: {candidates}')
        width, bits = selected[candidates[0]]
        group_shape = (*weight.shape[:-1], weight.shape[-1] // width)
        scales = original_param(self, name + suffix, lambda rng, shape: jnp.ones(shape, jnp.bfloat16), group_shape)
        if weight.dtype not in (jnp.int4, jnp.int8):
            # The abstract Flax graph builds the same scale leaf as the checkpoint.
            return weight
        assert (bits == 4) == (weight.dtype == jnp.int4)
        groups = weight.reshape((*group_shape, width)).astype(jnp.bfloat16)
        return (groups * scales[..., None]).reshape(weight.shape)

    def stream(params_path, **kwargs):
        root = {'driver': 'ocdbt', 'base': Path(params_path).as_uri() + '/'}
        context = ts.Context({'cache_pool': {'total_bytes_limit': 0}, 'data_copy_concurrency': {'limit': 2}, 'file_io_concurrency': {'limit': 4}})
        keys = ts.KvStore.open(root, context=context).result().list().result()
        names = sorted(k.decode().removesuffix('/.zarray') for k in keys if k.endswith(b'/.zarray'))
        arrays = {}
        gpu = jax.devices('gpu')[0]
        stored_bytes = 0
        for name in names:
            key = tuple(name.split('.')[1:])
            source = ts.open({'driver':'zarr', 'kvstore':root, 'path':name}, context=context).result().read().result()
            bits = 16
            if key[0] == 'PaliGemma' and source.size >= 65536 and source.ndim >= 2:
                bits = 4 if source.size >= 500_000_000 else 8
                signed = ml_dtypes.int4 if bits == 4 else np.int8
                cap = 7 if bits == 4 else 127
                last = source.shape[-1]
                width = last if last <= 128 else math.gcd(128, last)
                assert width >= 8, (name, width)
                selected[key] = (width, bits)
                grouped = source.reshape((-1, width))
                codes = np.empty(grouped.shape, dtype=signed)
                scales = np.empty(len(grouped), dtype=ml_dtypes.bfloat16)
                batch = max(1, 4 * 1024**2 // width)
                for start in range(0, len(grouped), batch):
                    block = grouped[start:start+batch].astype(np.float32)
                    scale = (np.abs(block).max(axis=1) / cap).astype(ml_dtypes.bfloat16)
                    np.copyto(scale, ml_dtypes.bfloat16(1), where=scale==0)
                    quant = np.rint(block / scale.astype(np.float32)[:,None]).clip(-cap,cap)
                    codes[start:start+batch] = quant.astype(np.int8).astype(signed)
                    scales[start:start+batch] = scale
                scale_key = (*key[:-1], key[-1] + suffix)
                scale_shape = (*source.shape[:-1], last//width)
                arrays[scale_key] = jax.device_put(scales.reshape(scale_shape),gpu).block_until_ready()
                compressed = codes.reshape(source.shape)
                stored_bytes += arrays[scale_key].on_device_size_in_bytes()
            else:
                compressed = source
            arrays[key] = jax.device_put(compressed,gpu).block_until_ready()
            stored_bytes += arrays[key].on_device_size_in_bytes()
            print(json.dumps(dict(stage='weight',name=name,bits=bits,shape=source.shape,resident_bytes=stored_bytes)),flush=True)
            del compressed,source
            if bits != 16:
                del grouped,codes,scales,block,quant,scale
            gc.collect()
        print(json.dumps(dict(stage='loaded',resident_bytes=stored_bytes,tensors=len(names),quantized_tensors=len(selected))),flush=True)
        return unflatten_dict(arrays)
    Scope.param = scaled_param
    model_api.restore_params = stream
