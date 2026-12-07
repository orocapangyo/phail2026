"""Use OpenPI's unmodified model, transforms and RNG with movable frozen state."""
import gc

import flax.nnx as nnx
import jax


class PiResidency:
    def __init__(self, policy):
        if policy._is_pytorch_model:
            raise ValueError("Expected the published JAX pi05_droid_jointpos checkpoint")
        model = policy._model
        graph, state = nnx.split(model)
        sample = type(model).sample_actions

        # Same graph/state JIT contract as openpi.shared.nnx_utils.module_jit.
        # Keep compiled code alive when the model weights move to another device.
        @jax.jit
        def compiled(weights, *args, **kwargs):
            return sample(nnx.merge(graph, weights), *args, **kwargs)

        self.compiled = compiled
        self.host = jax.block_until_ready(jax.device_put(state, jax.devices("cpu")[0]))
        self.gpu = state
        policy._sample_actions = self.infer
        policy._model = None

    def infer(self, *args, **kwargs):
        if self.gpu is None:
            raise RuntimeError("pi05 inference requested while the worker is parked")
        return self.compiled(self.gpu, *args, **kwargs)

    def activate(self):
        if self.gpu is None:
            self.gpu = jax.block_until_ready(jax.device_put(self.host, jax.devices("gpu")[0]))

    def park(self):
        if self.gpu is not None:
            jax.effects_barrier()
            self.gpu = None
            gc.collect()
