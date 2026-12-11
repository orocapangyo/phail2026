"""Three-way resident expert with the measured mixed W4/W8 OpenPI checkpoint representation."""
import os
import runpy

os.environ['XLA_FLAGS'] = '--xla_gpu_autotune_level=0'
os.environ['CUDA_MODULE_LOADING'] = 'LAZY'
from pi_mixed import install
install()
print('π0.5 worker precision=mixed-w4-w8', flush=True)
runpy.run_path('/opt/molmobot/pi_worker_bf16.py', run_name='__main__')
