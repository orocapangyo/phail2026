"""Select the OpenPI weight representation before JAX initializes its GPU backend."""
import os
import runpy

precision = os.environ.get('H3_PI_PRECISION', 'int8')
if precision == 'int8':
    os.environ['XLA_FLAGS'] = '--xla_gpu_autotune_level=0'
    os.environ['CUDA_MODULE_LOADING'] = 'LAZY'
    from pi_int8 import install
    install()
elif precision != 'bf16':
    raise ValueError('H3_PI_PRECISION must be int8 or bf16')
print(f'π0.5 worker precision={precision}', flush=True)
runpy.run_path('/opt/molmobot/pi_worker_bf16.py', run_name='__main__')
