"""Extend the pinned baseline worker to park its GPU weights between model selections."""
from pathlib import Path

p = Path('/opt/molmobot/bot_worker.py')
source = p.read_text()
marker = '    def do_GET(self):\n'
assert source.count(marker) == 1
p.write_text(source.replace(marker, marker + '''        if self.path in ('/park', '/activate'):
            # The incumbent gathers token embeddings on the host in all modes.
            emb = agent.model.transformer.wte
            del agent.model.transformer.wte
            try:
                agent.model.to('cpu' if self.path == '/park' else 'cuda')
            finally:
                agent.model.transformer.wte = emb
            torch.cuda.empty_cache()
'''))
