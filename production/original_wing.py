# The supplied classroom uses x along the cross-section and -z along the hall.
from mathutils import Quaternion
import itertools
def make_wing():
 frame()
 source=json.loads((D/'corridor.json').read_text('utf8'))
 collection('12 · 原版檐廊与教室')
 for title,rows in itertools.groupby(source['items'],lambda row:row[0]):
  for _,shape,x,y,z,dx,dy,dz,col,rotation,texture,uvScale in rows:
   if title=='41班门':
    x-=.111;z-=26.072
   if abs(z+27.9)<.05 and max(dx,dy,dz)>70:
    z=-13.5
    if shape==0:dz=27.
    else:dy=27.
    if texture:uvScale=[1.6,11.25]
   if z< -27.27 or z>.1:continue
   if abs(z+14.4)<.01 and max(dx,dz)>25:
    # Continue the original wall through the last pair of stacked crates.
    z=-(1.8+24.68)*.5
    if shape==0:dz=24.68-1.8
    else:dx=24.68-1.8;uvScale=[dx/2.2,1]
   if texture=='细砂抹灰' and shape==1 and dy>6.9 and y>3.4:
    a=max(z-dy*.5,-27);b=min(z+dy*.5,0)
    z=(a+b)/2;dy=b-a
   if shape==0 and y>3.56 and title.startswith('01'):continue
   if title.startswith('07'):x-=.02
   if texture:
    key,ext=source['textures'][texture]
    n=int(key[-2:])
    shine=.45 if n in [16,17,18,19] else .14 if 11<=n<=15 else .04 if n==4 else 0.
    key=key+':'+str(shine)+':'+format(col,'06x')
   else:
    key=format(col,'06x')
    if title.startswith('02') and col==16248540:key='fff3d8:3.2'
    if title.startswith('05') and col==16776432:key='f6f7ed:2.7'
   pos,indices,coords=source['geometries'][shape]
   Rm=Quaternion((rotation[3],*rotation[:3])).to_matrix()
   vertices=[]
   for a in range(0,len(pos),3):
    u,v,w=Rm@Vector((pos[a]*dx,pos[a+1]*dy,pos[a+2]*dz))
    vertices.append((x+u-16.38,-27-z-w,.1+y+v))
   faces=[tuple(indices[i:i+3]) for i in range(0,len(indices),3)]
   uvScale=uvScale or [1,1]
   uv=[(coords[i]*uvScale[0],coords[i+1]*uvScale[1]) for i in range(0,len(coords),2)] if texture else None
   geom(vertices,faces,key,uv)
  finish(title)
 for i in range(6):
  light(-14.665,-26.4+4.8*i,3.29,230,(1,.85,.68),.39)
 for x in [-22.9,-20.38,-17.86]:
  for y in [-7.39,-4.74,-2.67]:light(x,y,2.98,128,(.86,.93,1),.5)
 # Low threshold where the covered way meets the yard
 box(-12.46,-1.35,.037,.324,1.91,.075,'ada698')
 box(-12.692,-1.375,.091,.231,1.91,.025,metal)
 box(-12.55,-2.356,.638,.284,.125,1.07,wall)
 # Keep scene outside classroom wing untouched
 cam('06 · 41 班门口',(-14.3,-.73,1.66),(-15.92,-2.36,2.31),22)
 cam('07 · 回望',(-13.98,-2.95,1.65),(-15.79,-13.3,2.47),31)
 finish('门槛收边')
make_wing()
