"""Bake the outdoor walk grid, floor elevations and student meshes from both scenes."""
import base64
import gzip
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
W, H = 1600, 2000  # 25 cm cells, X east, row index south


def bake():
    floor = bytearray(W*H)
    raw = bytearray(W*H)
    with gzip.open(HERE/'data.gz', 'rt', encoding='utf-8') as f:
        campus = json.load(f)
    for name, group, origin, palette, verts, faces, ids, meta in campus:
        for face in faces:
            xs, ys, zs = zip(*(verts[i] for i in face))
            lo, hi = min(zs), max(zs)
            if lo > 1.92 or hi < .015:
                continue
            # Vertical surfaces at shin to head height obstruct passage. Ignore
            # the overhead bridge and small pieces of foliage above the trunks.
            if hi > .56:
                if group.startswith('07') and lo > .8:
                    continue
                x0 = max(0, math.floor((min(xs)+200)*4))
                x1 = min(W, math.floor((max(xs)+200)*4)+1)
                y0 = max(0, math.floor((250-max(ys))*4))
                y1 = min(H, math.floor((250-min(ys))*4)+1)
                if x0>=x1 or y0>=y1:
                    continue
                # Most wall faces are axial. Sample diagonal edges separately.
                if (x1-x0)*(y1-y0)>250 and hi-lo>.05:
                    for a,b in zip(face,face[1:]+face[:1]):
                        x,y,_ = verts[a]
                        X,Y,_ = verts[b]
                        n = max(1,math.ceil(8*math.hypot(x-X,y-Y)))
                        for i in range(n+1):
                            c=int((x+200+(X-x)*i/n)*4)
                            r=int((250-y+(y-Y)*i/n)*4)
                            if 0<=c<W and 0<=r<H:
                                raw[r*W+c]=1
                else:
                    for j in range(y0,y1):
                        raw[j*W+x0:j*W+x1]=bytes([1])*(x1-x0)
            elif hi-lo < .001 and len(face)>=3:
                # Scan-convert horizontal faces, including the curved tracks.
                coords=[((x+200)*4,(250-y)*4) for x,y in zip(xs,ys)]
                level=round(hi*100)
                for j in range(max(0,int(min(y for x,y in coords))),min(H,int(max(y for x,y in coords))+1)):
                    line=j+.5
                    cuts=sorted(x+(line-y)*(X-x)/(Y-y) for (x,y),(X,Y) in zip(coords,coords[1:]+coords[:1]) if (y<=line<Y or Y<=line<y))
                    for l,r in zip(cuts[::2],cuts[1::2]):
                        start=max(0,math.ceil(l-.5))
                        end=min(W,math.ceil(r-.5))
                        for k in range(j*W+start,j*W+end):
                            if floor[k]<level:
                                floor[k]=level
        if meta and meta['编号'] not in ('N16','S17'):
            # Fill the solid interior while keeping the ground-floor gallery.
            x,y,_=origin
            w=meta['轮廓宽度']/2-.7
            d=meta['轮廓进深']/2-3
            for j in range(int((250-y-d)*4),int((250-y+d)*4)+1):
                a=int((x+200-w)*4); b=int((x+200+w)*4)
                raw[j*W+a:j*W+b]=bytes([1])*(b-a)
    # Keep the avatar shoulder clear of obstacles. Keep underlying elevations.
    grid=bytearray(floor)
    for k,flag in enumerate(raw):
        if flag and W+1<=k<W*(H-1)-1:
            for b in (k-W,k,k+W):
                for i in (b-1,b,b+1):
                    grid[i]|=128
    with gzip.open(HERE.parents[1]/'src/model.gz', 'rt', encoding='utf-8') as f:
        source=json.load(f)
    models=[]
    for person in (0,1,2,3):
        models.append([[name,pos,tri,colors,mi,who[2]]
                       for name,pos,tri,colors,mi,uv,who in source['meshes']
                       if who and who[0]==person])
    payload=json.dumps({'models':models,'grid':base64.b64encode(grid).decode()},separators=(',',':'),ensure_ascii=False)
    return base64.b64encode(gzip.compress(payload.encode(),compresslevel=6,mtime=0)).decode()
