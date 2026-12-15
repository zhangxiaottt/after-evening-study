from pathlib import Path
import base64,json,os
os.chdir(Path(__file__).parent)
def data(p):return base64.b64encode(p.read_bytes()).decode()
assets={p.stem:'data:image/'+('png' if p.suffix=='.png' else 'jpeg')+';base64,'+data(p) for p in [Path('pave.jpg'),*Path().glob('sign*.png'),Path('bulletin.png'),*Path().glob('friend*.jpg'),*Path().glob('friend*.png')]}
s=Path('scene.html').read_text('utf8').replace('/*THREE*/',Path('node_modules/three/build/three.min.js').read_text('utf8')).replace('/*LICENSE*/',Path('node_modules/three/LICENSE').read_text('utf8')).replace('/*ASSETS*/',json.dumps(assets)).replace('/*MODEL*/',data(Path('model.gz')))
Path('refined.html').write_text(s,'utf8')
