"""Build a self-contained Three.js viewer. No external dependencies."""
import base64
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'src'


def encode(path):
    return base64.b64encode(path.read_bytes()).decode('ascii')


def build():
    html = (SRC / 'scene.html').read_text('utf-8')
    textures = {}
    for path in sorted((SRC / 'assets').iterdir()):
        if path.suffix not in ('.jpg', '.png'):
            continue
        mime = 'png' if path.suffix == '.png' else 'jpeg'
        textures[path.stem] = f'data:image/{mime};base64,{encode(path)}'
    for key, value in {
        'THREE': (SRC / 'three.min.js').read_text('utf-8'),
        'LICENSE': (SRC / 'THREE-LICENSE.txt').read_text('utf-8'),
        'ASSETS': json.dumps(textures, sort_keys=True),
        'MODEL': encode(SRC / 'model.gz'),
    }.items():
        token = '/*' + key + '*/'
        if html.count(token) != 1:
            raise ValueError(f'Expected a single {token} placeholder')
        html = html.replace(token, value)
    (ROOT / 'index.html').write_bytes(html.encode('utf-8'))


if __name__ == '__main__':
    build()
