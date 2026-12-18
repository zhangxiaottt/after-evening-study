"""Pack the standalone campus viewer after running model.py in Blender."""
import base64
from pathlib import Path
p = Path(__file__).resolve().parent
root = p.parents[1]
src = root / 'src'
s = (p / 'view.html').read_text('utf-8-sig')
for marker, data in [
    ('LICENSE', (src / 'THREE-LICENSE.txt').read_text('utf8')),
    ('/*LIB*/', (src / 'three.min.js').read_text('utf8')),
    ('DATA_HERE', base64.b64encode((p / 'data.gz').read_bytes()).decode()),
]:
    assert s.count(marker) == 1, marker
    s = s.replace(marker, data, 1)
(root / 'campus/index.html').write_bytes(s.encode('utf8'))
