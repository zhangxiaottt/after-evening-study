"""Pack the standalone campus viewer after running model.py in Blender."""
import base64
from paths import bake
from pathlib import Path
p = Path(__file__).resolve().parent
root = p.parents[1]
src = root / 'src'
s = (p / 'view.html').read_text('utf-8-sig')
for marker, data in [
    ('/*WALK_CODE*/', (p/'walk.js').read_text('utf-8-sig')),
    ('WALK_DATA', bake()),
    ('LICENSE', (src / 'THREE-LICENSE.txt').read_text('utf8')),
    ('/*LIB*/', (src / 'three.min.js').read_text('utf8')),
    ('DATA_HERE', base64.b64encode((p / 'data.gz').read_bytes()).decode()),
]:
    assert s.count(marker) == 1, marker
    s = s.replace(marker, data, 1)
(root / 'campus/index.html').write_bytes(s.encode('utf8'))

# Keep the original walk and the game as separate, offline-capable pages.
game = root / 'game'
game.mkdir(exist_ok=True)
for marker, filename in [
    ('/*GAME_EXTENSION*/', 'game.js'),
    ('</style>', 'game.css'),
    ('<body>', 'game.html'),
]:
    fragment = (p / filename).read_text('utf-8-sig')
    if marker == '</style>':
        fragment += marker
    if marker == '<body>':
        fragment = '<body class="game title">' + fragment
    assert s.count(marker) == 1, marker
    s = s.replace(marker, fragment)
s = s.replace('晚自习以后 · 校园框架', '晚自习以后 · 散场之前')
(game / 'index.html').write_bytes(s.encode('utf8'))
