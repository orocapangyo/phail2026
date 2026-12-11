"""Streaming symmetric INT8 weights for the pinned JAX pi05_droid_jointpos checkpoint."""
import gc
import json
from pathlib import Path

import jax
import jax.numpy as jnp
import numpy as np
import tensorstore as ts
from flax.core.scope import Scope
from flax.traverse_util import unflatten_dict
from openpi.models import model as model_api

def install():
    scales = {}
    original_param = Scope.param

    def scaled_param(self, name, *args, **kwargs):
        value = original_param(self, name, *args, **kwargs)
        if value.dtype != jnp.int8:
            return value
        path = tuple(self.path) + (name,)
        hits = [k for k in scales if k[-len(path):] == path]
        if len(hits) != 1:
            raise ValueError(f'Cannot resolve INT8 parameter {path}, matches={hits}')
        return value.astype(jnp.bfloat16) * jnp.asarray(scales[hits[0]], dtype=jnp.bfloat16)

    def stream(params_path, **kwargs):
        gpu = jax.devices('gpu')[0]
        base = {'driver': 'ocdbt', 'base': Path(params_path).as_uri() + '/'}
        context = ts.Context({'cache_pool': {'total_bytes_limit': 0}, 'data_copy_concurrency': {'limit': 2}, 'file_io_concurrency': {'limit': 4}})
        keys = ts.KvStore.open(base, context=context).result().list().result()
        names = sorted(k.decode().removesuffix('/.zarray') for k in keys if k.endswith(b'/.zarray'))
        arrays = {}
        nbytes = 0
        for name in names:
            path = tuple(name.split('.')[1:])
            data = ts.open({'driver':'zarr', 'kvstore':base, 'path':name}, context=context).result()
            shape = tuple(data.shape)
            floating = data.read().result()
            if path[0] == 'PaliGemma' and floating.size >= 65536 and len(shape) >= 2:
                # Round after dividing in float32, operating in small chunks on the host.
                flat = floating.ravel()
                window = 4 * 1024**2
                extrema = max(max(abs(float(flat[offset:offset+window].min())), abs(float(flat[offset:offset+window].max()))) for offset in range(0, flat.size, window))
                scale = float(np.asarray(extrema / 127.0 or 1.0, dtype=floating.dtype))
                quant = np.empty(flat.size, dtype=np.int8)
                for offset in range(0, flat.size, window):
                    block = flat[offset:offset+window].astype(np.float32) / scale
                    quant[offset:offset+window] = np.rint(block).clip(-127, 127).astype(np.int8)
                weights = quant.reshape(shape)
                scales[path] = scale
            else:
                weights = floating
            arrays[path] = jax.device_put(weights, gpu).block_until_ready()
            nbytes += arrays[path].nbytes
            print(json.dumps(dict(stage='weight',name=name,shape=shape,dtype=str(weights.dtype),resident_bytes=nbytes)), flush=True)
            del floating, weights
            if path in scales:
                del flat, quant, block
            gc.collect()
        print(json.dumps(dict(stage='loaded',resident_bytes=nbytes,int8_tensors=len(scales),tensors=len(arrays))), flush=True)
        return unflatten_dict(arrays)
    model_api.restore_params = stream
    Scope.param = scaled_param
