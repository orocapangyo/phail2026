"""Store the OpenPI checkpoint in its native serving dtype, retaining its Orbax tree."""
import json
import math
import shutil
import sys
from pathlib import Path

import tensorstore as ts

source, dest = map(Path, sys.argv[1:])
dest.mkdir(parents=True, exist_ok=True)
for name in ('_METADATA', '_CHECKPOINT_METADATA', '_sharding', 'array_metadatas'):
    p = source / name
    if p.is_dir():
        shutil.copytree(p, dest / name, dirs_exist_ok=True)
    elif p.is_file():
        shutil.copy2(p, dest / name)

def kvstore(directory):
    return {'driver': 'ocdbt', 'base': directory.as_uri() + '/'}

context = ts.Context({'data_copy_concurrency': {'limit': 1}, 'file_io_concurrency': {'limit': 2}})
src_kv = ts.KvStore.open(kvstore(source)).result()
for key in sorted(src_kv.list().result()):
    if not key.endswith(b'/.zarray'):
        continue
    name = key.decode().removesuffix('/.zarray')
    spec = {'driver': 'zarr', 'path': name}
    src = ts.open({**spec, 'kvstore': kvstore(source)}, context=context).result()
    metadata = json.loads(src_kv.read(key.decode()).result().value)
    assert metadata['dtype'] == '<f4', (name, metadata)
    metadata['dtype'] = 'bfloat16'
    output_chunk = metadata['chunks'].copy()
    while math.prod(output_chunk) * 2 > 16 * 1024**2:
        axis = max(range(len(output_chunk)), key=output_chunk.__getitem__)
        output_chunk[axis] = (output_chunk[axis] + 1) // 2
    metadata['chunks'] = output_chunk
    dst = ts.open({**spec, 'kvstore': kvstore(dest), 'metadata': metadata}, create=True, context=context).result()
    dst.write(ts.cast(src, ts.bfloat16)).result()
    print(name, flush=True)
