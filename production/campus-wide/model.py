"""全校体量模型。仅在 Blender 后台新场景运行。"""
import bpy, csv, random, math, json, gzip, base64, sys
from math import sin,cos,atan2,hypot,pi,tau
from mathutils import Vector
from pathlib import Path
P=Path(__file__).resolve().parent
ROOT=P.parents[1]
OUT=ROOT/'campus'
OUT.mkdir(exist_ok=True)
R=random.Random(24)
S=bpy.data.scenes.new('校园 · 晚自习以后')
bpy.context.window.scene=S
S.unit_settings.system='METRIC'
S.unit_settings.length_unit='METERS'
groups={}
def group(name):
 global col
 if name not in groups:
  c=bpy.data.collections.new(name); S.collection.children.link(c); groups[name]=c
 col=groups[name]
M={}
web=[]
def material(key):
 if key not in M:
  m=bpy.data.materials.new(key)
  rgb=[(int(key[i:i+2],16)/255)**2.2 for i in (0,2,4)]+[1]
  m.diffuse_color=rgb
  node=m.node_tree.nodes.get('Principled BSDF')
  node.inputs['Base Color'].default_value=rgb;node.inputs['Roughness'].default_value=.74
  if key=='ff3113':
   node.inputs['Emission Color'].default_value=rgb;node.inputs['Emission Strength'].default_value=1.4
  M[key]=m
 return M[key]
V=[];F=[];C=[]
def shape(pts,faces,color):
 i=len(V)
 V.extend((round(x-196,3),round(250-y,3),round(z,3)) for x,y,z in pts)
 F.extend(tuple(i+j for j in reversed(f)) for f in faces);C.extend([color]*len(faces))
def box(x,y,z,w,d,h,c,a=0):
 u,v=cos(a),sin(a)
 shape([(x+u*i*w/2-v*j*d/2,y+v*i*w/2+u*j*d/2,z+k*h) for k in (0,1) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c)
def line(x,y,X,Y,width,z,c,h=.04):
 box((x+X)/2,(y+Y)/2,z,hypot(X-x,Y-y),width,h,c,atan2(Y-y,X-x))
def disk(x,y,z,r,h,c,n=24,top=None):
 t=r if top is None else top
 shape([(x+rr*cos(tau*i/n),y+rr*sin(tau*i/n),zz) for zz,rr in [(z,r),(z+h,t)] for i in range(n)],[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],c)
def arc(x,y,z,r,w,c,a=0,b=tau,n=48):
 shape([(x+rr*cos(a+(b-a)*i/n),y+rr*sin(a+(b-a)*i/n),z) for i in range(n+1) for rr in (r-w/2,r+w/2)],[(i,i+1,i+3,i+2) for i in range(0,2*n,2)],c)
def finish(name,x=196,y=250,info=None):
 colors=list(dict.fromkeys(C));orig=(x-196,250-y,0)
 mesh=bpy.data.meshes.new(name)
 mesh.from_pydata([(i-orig[0],j-orig[1],k) for i,j,k in V],[],F)
 for c in colors:mesh.materials.append(material(c))
 ids=[colors.index(c) for c in C]
 mesh.polygons.foreach_set('material_index',ids);mesh.update()
 ob=bpy.data.objects.new(name,mesh);col.objects.link(ob);ob.location=orig
 if info:
  for k,v in info.items():ob[k]=v
 web.append([name,col.name,orig,colors,V.copy(),F.copy(),ids,info])
 V.clear();F.clear();C.clear()
 return ob
ivory='f4e9d8';red='ae5c47';rust='944b39';dark='435867';glass='416375';trim='fff4dd';roof='657785';light='bfcad0';grey='b2aea3';grass='96b37f';pave='d8c9b2'
def slope(x,y,z,w,d,h,c):
 w=w/2+.45;d=d/2+.5
 shape([(x+t*w,y+j,z+k) for t in (-1,1) for j,k in ((-d,0),(d,0),(0,h))],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],c)
 box(x,y,z+h-.06,w*2+.08,.32,.22,light)
# Architecture for the north facade and the forecourt. Units in metres.
tile='e9e5da';terra='95432d';steel='536168';stone='bebbb2'
def panel(x,y,z,w,h,c):
 shape([(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h)],[(0,1,2,3)],c)
def bar(x,y,z,X,Y,Z,r,c,n=6):
 v=Vector((X-x,Y-y,Z-z)).normalized()
 a=v.cross(Vector((0,0,1)) if abs(v.z)<.95 else Vector((1,0,0))).normalized()*r
 b=v.cross(a)
 pts=[tuple(Vector(t)+a*cos(i*tau/n)+b*sin(i*tau/n)) for t in ((x,y,z),(X,Y,Z)) for i in range(n)]
 shape(pts,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,n*2))],c)
def ball(x,y,z,r,c,n=12):
 pts=[]
 for j in range(7):
  a=(j/6-.5)*3.1
  pts.extend((x+r*cos(a)*cos(i*tau/n),y+r*cos(a)*sin(i*tau/n),z+r*sin(a)) for i in range(n))
 shape(pts,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(6) for i in range(n)],c)
def gate(x,y):
 # Two separate cantilevered canopies with rising outer ends.
 for a in (-1,1):
  X=x+17*a
  box(X,y+.45,.14,5.5,5,3.82,tile)
  box(X,y+.45,0,5.8,5.25,.55,steel)
  box(X,y-2.14,1.17,4.93,.18,1.98,'324653')
  for i in (-2,-1,0,1,2):box(X+i*1.18,y-2.27,1.15,.07,.09,2.04,light)
  box(X-3.28*a,y,.12,1.45,5.5,5.32,stone)
  box(X-3.28*a,y,5.38,2.5,6,.45,trim)
  box(X-3.28*a,y,5.79,1.52,1.52,.34,red)
  for j in range(22):
   pts=[]
   for t in [j/22,(j+1)/22]:
    q=x+a*(12.6+14.25*t)
    z=.28+4.46*(1-t**2.75)
    for dy,dz in [(-3,0),(3,0),(3,.35+.75*t),(-3,.35+.75*t)]:pts.append((q,y+dy,z+dz))
   shape(pts,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(0,3,2,1),(4,5,6,7)] if a>0 else [(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0),(0,1,2,3),(4,7,6,5)],'f4e9cf')
  for k in range(12):
   q=x+a*(7.3+.48*k)
   for dz in (.23,1.59):bar(q,y,dz,q+a*.48,y,1.82-dz,.036,steel)
   bar(q,y,.22,q,y,1.65,.031,light)
  for k in range(8):
   q=x+a*(.95+1.88*k)
   disk(q,y-6.9,.04,.22,.18,stone)
   ball(q,y-6.9,.42,.33,'9c9fa1')
 box(x,y,0,15.1,1.1,2.43,stone)
 for i in range(12):
  for j in range(3):box(x+(i-5.5)*1.24,y-.58,.1+.77*j,1.224,.1,.75,'e0dacf')
 box(x,y-1,.09,16,1.52,.39,'989c96')
 box(x,y-1,.48,15.5,1.24,.36,'617b39')
 for i in range(13):ball(x+1.13*(i-6),y-1,.79,.39 if i%3 else .6,'4b703e',7)
def airunit(x,y,z,a):
 box(x,y,z,.93,.41,.69,'c6ccc7')
 box(x-.1,y+a*.22,z+.09,.61,.06,.52,'75817e')
 for j in range(3):box(x-.1,y+a*.26,z+.18+.135*j,.6,.04,.029,light)
def north(x,y,w,d,n,main):
 f=3.61;h=f*n+.41
 # Tile-clad front with discrete punched openings; the yard side has a covered gallery.
 front=y-d/2;back=y+d/2
 inset=0 if main else 2.65
 box(x,y-inset/2,.16,w,d-inset,h-.16,tile)
 box(x,y-inset/2,.13,w+.32,d-inset+.3,.75,'747b7c')
 box(x,y,h-.12,w+.56,d+.45,1.52,terra)
 slope(x,y,h+1.4,w+.76,d+.62,1.56,'788794')
 for a in [-1,1]:
  box(x,y+a*(d/2+.36),h+1.29,w+1.54,.38,.27,'4b555d')
 for j in range(1,int(w/2)):panel(x-w/2+j*2,front-.012,.89,.021,h-1.02,'b7bab3')
 if main:
  box(x,front-.51,.23,13,1.18,h+1.29,tile)
  box(x,front-.59,h,13.4,1.6,2,terra)
  box(x,front-.62,h+2,14,2,.24,steel)
  box(x,front-.19,.4,w-.18,.46,3.9,'4c5456')
  for j in range(1,n):
   z=.42+f*j+.65
   for a in (-1,1):
    box(x+a*3.07,front-1.14,z,5.53,.2,2.03,'386068')
    for k in range(1,7):panel(x+a*3.07+(k-3.5)*.79,front-1.26,z,.063,2.04,'b3c9c9')
    panel(x+a*3.07,front-1.27,z+1.43,5.6,.064,'b3c9c9')
  for k in range(-5,6):box(x+1.42*k,front-1.21,.46,1.32,.2,3.2,'273e48')
  box(x,front-1.83,3.62,22,3.79,.72,'313b48')
  box(x,front-1.87,4.34,22.46,3.93,.14,'a9b5bc')
  for i in range(4):box(x,front-2,.08+i*.126,17-i*.3,5.8-i*.72,.13,grey)
  for a in (-1,1):
   for k in [4.5,9.8]:box(x+a*k,front-3,.14,.34,.36,3.53,light)
 count=12 if main else round(w/3.7)
 for a in (-1,1):
  Y=front if a<0 else back-inset
  for j in range(n):
   z=.39+j*f
   if main and a==-1 and not j:continue
   for k in range(count):
    X=x+(k+.5-count/2)*w/count
    if main and a==-1 and abs(X-x)<6.55:continue
    if not main and abs(X-196)<27:continue
    pane=R.choice(['283e4e','304756','405c6a','2d404c','546a72'])
    box(X,Y+a*.042,z+.97,1.96,.17,1.9,steel)
    panel(X,Y+a*.148,z+1.04,1.84,1.77,pane)
    panel(X,Y+a*.156,z+1.04,.065,1.78,light)
    panel(X,Y+a*.162,z+2.3,1.84,.044,light)
    box(X,Y+a*.18,z+.9,2.19,.36,.09,stone)
    if j>0 and (j*7+k)%4==0:airunit(X+.72,Y+a*.28,z+.09,a)
   if inset and a>0:
    box(x,back-1.26,z-.12,w+.22,3.04,.24,ivory)
    if j:box(x,back,z+.12,w,.23,1.05,stone)
    for i in range(14):box(x-w/2+i*w/13,back,z,.46,.44,f,ivory)
 if not main:
  side=1 if x<196 else -1
  X=x+side*(w/2-2.4)
  box(X,front-.28,.23,4.8,.74,h+.7,'ede6db')
  box(X,front-.54,.2,4.94,.25,1.35,steel)
  box(X,front-.32,h+.75,5.22,1,.28,terra)
 else:
  for q in [-1,1]:box(x+q*w/2,y,.22,.23,4.9,h-.14,'4c6771')

def accents(x,y,w,d,n,t,face):
 hfloor=3.26 if t=='dorm' else 3.61
 h=n*hfloor+.36
 if t=='hall':
  # Dining hall glazing, stairs, and the message from the night scene.
  X=x-w/2-2.38
  for i in range(-6,7):
   box(X,y+1.36*i,.32,.12,.1,3.22,light)
   if i%2:box(X-.085,y+1.36*i,1.19,.07,.05,.52,ivory)
  for j in range(4):box(X-1.7+j*.37,y,.06+j*.102,3.7-.74*j,17.21,.105,'ada99d')
  for a in [-1,1]:
   for i in range(5):box(X-3+i*.71,y+a*8.3,.33,.06,.06,.87,steel)
   box(X-1.6,y+a*8.3,1.16,3.2,.08,.08,steel)
  box(X-.57,y,3.55,2.95,21,.33,tile)
  box(X-.78,y,3.88,.32,16.6,2.46,steel)
  box(X-.96,y,3.99,.09,16.4,2.24,'2c1920')
  if code=='S10':
   # Reuse the project LED bitmap as horizontal runs of lit pixels.
   im=bpy.data.images.load(str(ROOT/'src/assets/signled.png'))
   W,H=im.size; pixels=im.pixels[:]
   for row in range(42):
    start=None
    for k in range(299):
     on=k<298 and pixels[4*(min(H-1,row*6+3)*W+k*6+3)]>.25
     if on and start==None:start=k
     if not on and start!=None:
      yy=y-8.08+start*.054;Y=y-8.08+k*.054;z=4.04+row*.051
      shape([(X-1.04,yy,z),(X-1.04,yy,z+.048),(X-1.04,Y,z+.048),(X-1.04,Y,z)],[(0,1,2,3)],'ff3113')
      start=None
   bpy.data.images.remove(im)
  return
 if t not in ['teach','dorm','lab','main']:return
 for a in (-1,1):
  corr=t=='teach' and a==(1 if face=='S' else -1)
  Y=y+a*d/2;fy=Y-a*(2.65 if corr else 0)
  count=max(3,round(w/(4.5 if t=='teach' else 3.9 if t=='dorm' else 5.6)))
  span=w/count
  for j in range(n):
   z=.38+hfloor*j
   if corr and j:box(x,Y,z+1.19,w+.23,.41,.105,'65665f')
   for k in range(count):
    X=x-w/2+span*(k+.5)
    panel(X,fy+a*.267,z+hfloor*.58,span*.75,.064,light)
    if corr and k%2==0:
     box(X-.79,fy+a*.24,z+.03,1.31,.17,2.56,ivory)
     box(X-.79,fy+a*.36,z+.04,1.13,.11,2.18,'36574f')
     panel(X-.79,fy+a*.45,z+1.31,.89,.66,'203333')
     box(X+.1,fy+a*.72,z+2.61,.085,1.1,.49,'246150')
     box(X,Y-a*1.42,z+3.34,1.71,.32,.13,'f9efcf')
     if not j:
      for m in range(4):
       q=X-1.5+.72*m
       box(q,Y-a*.47,z,.68,.69,.56,'825343')
       box(q,Y-a*.47,z+.54,.69,.7,.06,'5a433a')
       box(q,Y-a*.84,z+.37,.2,.08,.07,ivory)
       box(q,Y-a*.113,z+.36,.2,.042,.065,ivory)
    if t=='dorm' and (k+j)%3==0:airunit(X+.45,fy+a*.39,z+.07,a)
    if t=='dorm' and j>0:
     box(X,Y+a*.49,z+.76,2.95,.65,.087,stone)
     box(X,Y+a*.76,z+1.48,2.94,.05,.06,steel)
     for i in [-1,0,1]:box(X+1.42*i,Y+a*.76,z+.8,.049,.059,.69,steel)
    if j==0 and k%3==0 and abs(X-x)>4:
     box(X,Y+a*.88,.14,2.5,1.18,.42,'a88e7a')
     box(X,Y+a*.88,.52,2.33,1.05,.54,'61805b')
  for u in [-1,1]:
   X=x+u*(w/2-1.74)
   box(X,Y+a*.54,.22,.103,.119,h,'8a8c87')
   box(X,Y+a*.5,h-.14,.14,.78,.18,'8a8c87')
 if t=='main' and code=='S09':
  # Arched centre visible beyond the north courtyard.
  X=x;Y=y-d/2-1.52
  box(X,Y,1,9,.29,h+1,'f1ebe1')
  box(X,Y-.23,1,7.6,.23,h-3.82,'3d5258')
  for j in range(24):
   a=j*pi/24;b=(j+1)*pi/24
   shape([(X,Y-.37,h-2.85),(X+3.8*cos(a),Y-.37,h-2.85+3.8*sin(a)),(X+3.8*cos(b),Y-.37,h-2.85+3.8*sin(b))],[(0,1,2)],'3d5258')
  for q in [-2,0,2]:box(X+q,Y-.46,1,.11,.14,h-.9,light)
  for j in range(1,5):box(X,Y-.47,j*3.6,7.6,.18,.14,light)
  box(X,Y-.35,h+1.65,10,1.2,.51,terra)

def build(x,y,w,d,n,t,face):
 s=1 if face=='S' else -1
 if t=='gate':
  for u in (-1,1):
   box(x+u*w*.36,y,0,w*.22,d,4.2,red)
   box(x+u*w*.36,y+s*d/2,1.2,w*.18,.18,2.1,glass)
   for q in [.22,.46]:box(x+u*q*w,y,0,1.3,d+.8,6.9,ivory)
  box(x,y,5.5,w,d*.7,1.25,red);box(x,y,6.75,w+2,d,.27,trim)
  return
 hall=t=='hall';teach=t=='teach';dorm=t=='dorm';main=t=='main'
 f=5.2 if hall else 3.26 if dorm else 3.61
 h=f*n+.36
 wall=R.choice(['e2c09d','e4ba97','e2c3a0']) if dorm else ('f2e4d5' if teach else 'e9d6bd')
 box(x,y,0,w+.8,d+.8,.45,grey)
 inset=2.65 if teach else 0
 box(x,y-s*inset/2,.36,w,d-inset,h-.36,wall)
 for a in (-1,1):
  outside=y+a*d/2;corridor=teach and a==s
  fy=outside-a*(inset if corridor else 0)
  count=max(3,round(w/(4.5 if teach else 3.9 if dorm else 5.6)))
  span=w/count
  for j in range(n):
   z=.38+j*f
   box(x,fy+a*.06,z+.86,w,.16,f*.53,glass if not corridor else dark)
   for i in range(count+1):
    X=x-w/2+i*span
    box(X,fy+a*.13,z,min(1.25,span*.26) if i not in [0,count] else .48,.28,f,red if i%4==0 else wall)
    if i<count:box(X+span*.5,fy+a*.16,z+.86,.104,.12,f*.54,light)
   box(x,fy+a*.13,z+.71,w+.3,.3,.17,ivory)
   if corridor:
    box(x,outside-a*1.26,z-.09,w+.6,3.25,.25,ivory)
    if j:box(x,outside,z+.16,w,.29,1.03,'d8bc9d')
    for i in range(count+1):box(x-w/2+i*span,outside,z,.55,.51,f,ivory)
   else:box(x,fy+a*.13,z+f-.22,w+.42,.34,.23,trim)
  if not corridor:
   for u in [-1,1]:
    box(x+u*(w*.5-.84),outside+a*.18,.3,1.7,.56,h,red)
  if not teach:
   box(x,outside+a*.21,.34,4,.8,2.93,dark)
   box(x,outside+a*.82,3.26,6.1,2.36,.34,ivory)
   box(x,outside+a*1.2,.06,5.8,2.65,.19,grey)
 for u in [-1,1]:
  box(x+u*w/2,y,0,.23,d*.68,h,red if not hall else ivory)
  box(x+u*(w/2+.15),y,.8,.16,d*.23,h-1.3,glass)
  for j in range(n):box(x+u*(w/2+.22),y,.4+j*f,.22,d*.26,.58,trim)
 box(x,y,h,w+1,d+.9,.36,ivory)
 if hall:
  for j in range(3):slope(x,y+d*(j-1)/3,h+.36,w,d/3-.6,1.25,'c1cbd0')
  box(x-w/2-1,y,.15,2.2,d*.75,h,glass)
  for i in range(-3,4):box(x-w/2-2.2,y+i*4,0,.45,.46,h+.4,trim)
  box(x-w/2-1.6,y,h,4,d*.79,.42,ivory)
 elif main:
  box(x,y,h+.37,w,d,.12,roof)
  box(x,y,h+.5,w*.42,d*.86,2.8,red)
  box(x,y,h+3.3,w*.47,d+.2,.48,ivory)
  for a in [-1,1]:
   box(x,y+a*(d/2+.5),.38,12,1.1,h+1.25,glass)
   for i in (-6,-3,0,3,6):box(x+i,y+a*(d/2+1.2),.35,.5,.68,h+1.7,trim)
   box(x,y+a*(d/2+.7),h+1.7,15,2.9,.45,trim)
 else:
  slope(x,y,h+.36,w,d,1.65 if n>=3 else .9,roof)
  if dorm:
   for i in range(9):
    X=x+(i-4)*w/10
    box(X,y+3,h+1.63,w/11,3.23,.16,'3e5965')
    box(X,y+1.5,h+1.8,w/11,.39,.32,light)
  if teach:
   X=x+(-1 if x<196 else 1)*(w/2-5.5)
   box(X,y,h+.35,6.6,d+.24,2.3,red);box(X,y,h+2.65,7,d+.65,.26,ivory)
rows=list(csv.reader((P/'buildings.csv').read_text('utf-8-sig').splitlines()))[1:]
for code,zone,name,x,y,w,d,n,t,face in rows:
 group({'北区':'01 北区','南区':'02 南区','西南区':'03 西南区'}[zone])
 x,y,w,d,n=map(int,(x,y,w,d,n))
 if code=='N16':gate(x,y)
 elif code in ('N01','N02','N05'):north(x,y,w,d,n,t=='main')
 else:
  build(x,y,w,d,n,t,face)
  accents(x,y,w,d,n,t,face)
 finish(code+' · '+name,x,y,{'编号':code,'暂定层数':n,'轮廓宽度':w,'轮廓进深':d,'校核':'位置据影像估算，名称与层数待确认'})
group('04 连廊与院落')
def bridge(i,x,y,l,n=4,w=5):
 for j in range(1,n+1):
  z=j*3.61+.3
  box(x,y,z,w,l,.3,ivory)
  if j<n:
   for a in (-1,1):box(x+a*(w/2-.14),y,z+.3,.25,l,1,red)
 for a in (-1,1):
  for k in range(1,int(l/6)+2):
   box(x+a*(w/2-.37),y-l/2+l*k/(int(l/6)+2),0,.61,.61,3.61*n+.3,ivory)
 finish('L%02d · 架空连廊'%i,x,y)
for i,(x,y,l) in enumerate([(175,81.5,16),(217,81.5,16),(172,309,32),(222,309,32),(178,372,30),(217,372,30),(178,411.5,20),(217,411.5,20),(92,405,27),(338,378,8),(338,425,8),(338,471,8)]):
 if i<9:bridge(i+1,x,y,l)
 else:
  box(x,y,0,l,8,17.2,red);box(x,y,17.2,l+.5,8.5,.36,trim)
  finish('L%02d · 公寓连接体'%(i+1),x,y)
group('05 底座及环路')
box(196,250,-7,426,520,6.4,'ddd7c6')
box(196,250,-.6,425,519,.37,'f0ebdf')
box(196,250,-.23,393,483,.23,'cfccba')
for xx,yy,w,d in [(195,5,424,12),(397,250,12,495),(-7,250,10,495),(195,497,414,12)]:
 box(xx,yy,-.2,w,d,.22,'899699')
 for i in range(0,int(max(w,d)/10)):
  if w>d:box(xx-w/2+6+i*10,yy,.025,5,.18,.018,trim)
  else:box(xx,yy-d/2+6+i*10,.025,.18,5,.018,trim)
for x,y,w,d in [(110,251,9,458),(282,250,8,452),(196,246,384,9),(196,234,172,5),(196,110,168,5),(195,181,166,5),(195,46,378,5),(197,465,163,6),(340,85,98,6),(340,160,100,6),(337,273,104,6),(337,358,102,7),(338,401,103,5),(338,446,103,5),(51,298,107,5),(54,451,104,6),(336,118,5,130),(388,252,4,463),(290,244,4,450),(300,184,26,4)]:
 box(x,y,-.01,w,d,.083,'a4aa9f')
for x,y,w,d in [(195,255,17,457),(195,52,95,52),(195,86,167,46),(195,308,163,105),(197,393,160,65),(196,447,110,47),(335,287,83,23),(334,245,90,28),(76,399,50,87),(40,300,77,28),(154,165,65,30),(339,114,92,124),(338,407,89,146)]:
 box(x,y,.075,w,d,.024,pave)
for j in range(18):
 for y0,y1 in [(24,60),(106,274),(295,320),(341,417),(441,480)]:
  if j*10+y0<y1:box(195,y0+j*10,.101,17,.3,.013,'ae9b86')
for x,y,w,d in [(151,130,67,34),(242,136,63,51),(331,258,85,29),(48,222,86,38),(150,377,48,24),(243,377,47,24),(154,308,24,23),(246,308,24,23),(337,60,11,27),(149,452,12,20),(246,452,12,20),(244,36,54,23),(140,36,55,23),(60,275,19,24),(336,30,88,19),(59,29,82,15),(45,440,25,8)]:
 box(x,y,.1,w,d,.13,grass)
for x,y in [(242,136),(150,130),(332,258),(47,222)]:
 for a in (-1,1):line(x-22,y+a*12,x+22,y-a*12,2.05,.24,'f1dfba')
 disk(x,y,.25,6.4,.12,'e1d3b4')
 disk(x,y,.38,4.2,.43,'c5b59a')
 disk(x,y,.82,3.6,.1,'83b7b3')
for y in [117,177,230,264,365,411,457]:
 for a in (-1,1):
  for i in range(6):box(195+a*(9.8+i*.9),y,.115,.53,4,.022,trim)
for y in [21,484]:
 for i in [-1,1]:
  for x in range(11 if y==21 else 6,167,5):
   box(196+i*x+i*20,y,.12,.52,.55,1.9,'b09b81')
   box(196+i*(x+2.5)+i*20,y,.37,5,.18,1.1,'8d9991')
for x in (1,390):box(x,252,0,.38,463,1.53,'ae9b86')
finish('台地 · 校园道路与广场')
group('06 运动设施')
def field(X,Y,r,L,lanes,fieldW,H):
 def stadium(r,z,c):
  box(X,Y,.12,r*2,L,z-.12,c)
  for s in [-1,1]:disk(X,Y+s*L/2,.12,r,z-.12,c,64)
 stadium(r,.25,'bf6251'); stadium(r-lanes,.285,'558d62')
 for i in range(lanes+1):
  q=r-i-.07
  for a in [-1,1]:
   box(X+a*q,Y,.3,.105,L,.012,trim)
   arc(X,Y+a*L/2,.31,q,.104,trim,0 if a==1 else pi,pi if a==1 else tau)
 for j in range(12):box(X,Y-H/2+H*(j+.5)/12,.32,fieldW,H/12,.02,'699e68' if j%2==0 else '76aa70')
 for s in [-1,1]:
  box(X+s*fieldW/2,Y,.35,.18,H,.03,trim)
  y=Y+s*H/2
  box(X,y,.35,fieldW,.17,.03,trim)
  for w,d in [(.6,.153),(.28,.055)]:
   box(X,y-s*H*d,.35,fieldW*w,.15,.03,trim)
   for a in [-1,1]:box(X+a*fieldW*w/2,y-s*H*d/2,.35,.15,H*d,.03,trim)
  for a in [-1,1]:box(X+a*.057*fieldW,y,.35,.18,.18,H*.023,trim)
  box(X,y,.35+H*.023,.114*fieldW,.18,.18,trim)
 box(X,Y,.35,fieldW,.18,.035,trim);arc(X,Y,.39,.14*fieldW,.19,trim)
 disk(X,Y,.36,.35,.05,trim)
 finish('北 · 田径场与足球场' if lanes==8 else '西南 · 小操场',X,Y)
field(55,110,44,85,8,65,105)
field(29,373,22,53,5,29,54)
for x,y,w in [(8,110,74),(54,373,43)]:
 for i in range(6):box(x+2-i*.79,y,.12,.81,w,.46*(i+1),'d9c3a7' if i%2 else 'eee6d8')
 for i in [-1,0,1]:box(x-2,y+i*w*.29,.12,.46,.46,5.8,grey)
 box(x,y,5.89,7,w*.72,.48,light)
finish('西侧看台')
for x,y in [(132,203),(153,203),(174,203),(214,203),(235,203),(67,333),(88,333)]:
 box(x,y,.12,20,35,.065,'c88b6f')
 box(x,y,.19,15,28,.05,'699e8b')
 for a in [-1,1]:
  box(x+7.5*a,y,.25,.114,28,.02,trim)
  box(x,y+14*a,.25,15,.11,.02,trim)
  box(x,y+11*a,.25,5,6,.02,'cf9165');arc(x,y+8*a,.28,1.8,.11,trim)
  box(x,y+14.75*a,.25,.15,.15,3.4,dark);box(x,y+14*a,3,1.82,.1,1.02,trim)
 box(x,y,.25,15,.12,.03,trim);arc(x,y,.28,1.8,.11,trim)
finish('篮球场组')
group('07 绿化')
def tree(x,y,r=2.7):
 r*=R.uniform(.76,1.15)
 disk(x,y,.16,.27,3.5,'826752',6,.16)
 h=R.uniform(2.2,3.5)
 c=R.choice(['597e5b','69905c','698a5e','7b9857','53765c','a6a755','6c9667','8eaa6b'])
 n=8
 pts=[]
 for j,(a,z) in enumerate([(.62,0),(1,.54),(.72,1.45),(.21,1.93)]):
  for k in range(n):
   t=k*tau/n+j*.37;rr=r*a*R.uniform(.86,1.14)
   pts.append((x+rr*cos(t),y+rr*sin(t),h+(z+R.random()*.17)*r))
 fs=[tuple(reversed(range(n))),tuple(range(24,32))]
 for i in range(24):
  b=i+1 if i%8!=7 else i-7
  fs.extend([(i,b,b+8),(i,b+8,i+8)])
 shape(pts,fs,c)
for x,lo,hi in [(104,29,470),(116,26,470),(276,30,470),(288,29,471),(385,199,355),(4,32,228),(184,114,228),(206,114,228),(103,250,477)]:
 if x==103:continue
 for y in range(lo,hi,8):
  if (x>=276 and 298<y<341) or 230<y<251 or 42<y<50 or 277<y<295 or 342<y<360 or 386<y<402:continue
  tree(x,y,2.14)
for y in [17,26,241,489,224,268]:
 for x in range(8,385,7):
  if (y<=26 and 163<x<227) or 173<x<219 or 103<x<116 or 276<x<289 or (y==224 and x>243) or (y==268 and x<118) or (y==241 and 81<x<105):continue
  tree(x,y,2.48)
for x,y,w,d in [(151,130,57,27),(242,136,55,37),(333,260,74,24),(45,222,68,33),(150,377,39,18),(243,377,39,18),(332,28,81,14),(133,34,35,14),(251,34,40,14),(141,449,18,23),(254,449,17,23),(41,282,32,14)]:
 for i in range(0,w,7):
  for j in range(0,d,7):
   a=i-w/2;b=j-d/2
   if abs(abs(a)*.54-abs(b))<3 or (x==41 and j<6):continue
   tree(x+a+R.uniform(-1,1),y+b+R.uniform(-1,1),3)
finish('树阵 · 庭院及行道树')
group('08 正门广场与旗台')
box(195,44,.105,55,41,.038,'bdbbb2')
for i in range(-7,8):box(195+i*3.5,44,.144,.055,40,.008,'a19f96')
for i in range(12):box(195,24+i*3.5,.144,54,.055,.009,'a19f96')
for i in range(3):disk(195,45,.17+i*.2,4.25-i*.56,.204,'e6e4df',12)
disk(195,45,.78,.44,.72,light)
disk(195,45,1.5,.108,14.4,'d7d4c6',10,.061)
ball(195,45,15.95,.13,'e5c985')
for a in (-1,1):
 for j in range(8):
  box(195+22.3*a,29+j*4.15,.15,2.85,3.91,.3,light)
  box(195+22.3*a,29+j*4.15,.45,2.62,3.63,.56,'53724a')
finish('入口广场 · 旗台及绿篱',195,45)
def fir(x,y,h):
 disk(x,y,.14,.25,h*.8,'745d4c',7,.12)
 for i in range(5):disk(x,y,h*(.13+i*.145),h*(.253-.036*i),h*(.38-i*.019),['2a5549','345d49','426950','4b7050','557e62'][i],10,.08)
for a in (-1,1):
 for k in range(8):
  fir(195+a*(27+5.9*k),32,9+R.random()*4)
  fir(195+a*(26+6*k),52,10+R.random()*4)
for k in range(11):fir(21+k*7,202,6.9+R.random()*3)
finish('广场雪松与球场乔木')
group('09 体育细节')
for x,y,r,L,ww,H in [(55,110,44,85,65,105),(29,373,22,53,29,54)]:
 for a in [-1,1]:
  gy=y+a*H/2
  q=ww*.057
  gh=H*.023+.35
  for b in (-1,1):
   box(x+q*b,gy+a*.8,.4,.08,1.6,.08,trim)
   bar(x+q*b,gy,gh,x+q*b,gy+a*1.5,.4,.056,trim)
   arc(x+ww*b/2,gy,.41,ww*.017,.11,trim,0,tau,16)
  for j in range(14):
   X=x+q*(2*j/13-1)
   bar(X,gy,gh,X,gy+a*1.5,.4,.017,trim,4)
  for j in range(8):box(x,gy+a*1.5*j/7,gh-(gh-.4)*j/7,2*q,.036,.036,trim)
  disk(x,gy-a*H*.108,.4,.14,.03,trim)
  box(x+a*(r-3.9),y+L*.4,.32,7.7,.18,.013,trim)
  for j in range(1,8):box(x+a*(r-j+.45),y-L*.35+j*1.24,.32,.9,.22,.013,trim)
for X,Y,W in [(55,110,46),(29,373,24)]:
 for a in [-1,1]:
  for j in range(-4,5):
   x=X+a*W;y=Y+j*(12 if W==46 else 7)
   if a<0:continue
   box(x,y,0,.14,.16,3.6,'345c50')
   if j<4:
    for h in [.2,1.8,3.52]:box(x,y+(6 if W==46 else 3.5),h,.06,12 if W==46 else 7,.07,'547563')
for x,y in [(132,203),(153,203),(174,203),(214,203),(235,203),(67,333),(88,333)]:
 for a in (-1,1):
  box(x,y+14.4*a,3.46,.14,.86,.14,'21554a')
  box(x,y+13.8*a,3.16,.58,.52,.07,red)
  arc(x,y+a*13.42,3.19,.28,.072,terra,0,tau,16)
  for j in range(8):
   ang=j*tau/8
   bar(x+.27*cos(ang),y+a*13.42+.27*sin(ang),3.16,x+.16*cos(ang),y+a*13.42+.16*sin(ang),2.83,.013,ivory,4)
  for u in [-1,1]:box(x+2.5*u,y+11*a,.281,.12,6,.015,trim)
  arc(x,y+12*a,.303,6.12,.13,trim,0 if a<0 else pi,pi if a<0 else tau,32)
finish('球门网 · 边界 · 篮圈和三分线')
group('10 路灯与庭院')
for x in [106,113,279,285]:
 for j in range(15):
  y=36+j*31
  if (x<110 and y<201) or (x>=279 and 300<y<340):continue
  a=-1 if x in (113,285) else 1
  disk(x,y,.19,.19,.46,steel,8)
  disk(x,y,.6,.093,4.77,steel,8,.062)
  bar(x,y,5.36,x+1.18*a,y,5.69,.078,steel)
  box(x+1.44*a,y,5.53,.81,.42,.16,steel)
  box(x+1.44*a,y,5.47,.75,.38,.065,ivory)
for x,y in [(124,115),(124,143),(226,116),(254,116),(226,157),(254,157),(150,228),(232,228),(133,317),(248,317),(156,368),(244,368),(149,458),(239,458),(308,266),(351,266)]:
 for i in (-1,1):box(x+i*.95,y,.18,.23,.64,.58,steel)
 for j in range(4):box(x,y-.3+.19*j,.76,2.6,.17,.094,'9c6946')
 for j in range(2):box(x,y+.34,.93+.22*j,2.6,.1,.17,'ae7954')
 for i in (-1,1):box(x+i,y+.34,.64,.1,.1,.65,steel)
finish('路灯 · 木椅')
# Parking courts and individual cars on the southwestern hardstand.
box(53,302,.102,90,22,.05,'9a9e9b')
for x in range(13,97,3):box(x,307,.154,.1,6,.024,trim)
for i in [1,2,5,8,9,11,18,19,21,23,26]:
 x=13+i*3+1.5;y=307+R.uniform(-.3,.3)
 c=R.choice(['e8e7e1','657885','40505b','954736','b7bcc0'])
 box(x,y,.42,1.91,4.63,.76,c)
 box(x,y+.17,1.17,1.71,2.74,.62,'455b67')
 box(x,y+.17,1.76,1.78,2.66,.12,c)
 for a in (-1,1):
  for b in (-1,1):
   bar(x+a*.8,y+b*1.49,.51,x+a*1.01,y+b*1.49,.51,.35,'30373c',10)
   box(x+a*.64,y+b*2.32,.79,.4,.08,.16,trim if b>0 else red)
finish('西南院 · 停车区')

group('11 视角及灯光')
def camera(name,pos,scale):
 c=bpy.data.cameras.new(name);c.type='ORTHO';c.ortho_scale=scale;c.clip_end=3000
 ob=bpy.data.objects.new(name,c);col.objects.link(ob)
 ob.location=pos;ob.rotation_euler=(Vector((0,0,4))-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 return ob
cam=camera('01 鸟瞰', (315,-690,780),688)
top=camera('02 总平面',(0,0,900),570)
def perspective(name,pos,target,lens):
 ob=camera(name,pos,100);ob.data.type='PERSP';ob.data.lens=lens
 ob.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 return ob
entry=perspective('03 从北门望向教学区',(-1,281,16),(-1,188,6.4),29)
walk=perspective('04 走进檐廊',(70,-112,2.1),(30,-106,3.4),25)
ledview=perspective('05 餐厅门前',(80,-71,3.25),(99,-71,5.4),24)
S.camera=cam
sun=bpy.data.lights.new('斜阳','SUN');sun.energy=2.55;sun.angle=.13
lamp=bpy.data.objects.new('斜阳',sun);col.objects.link(lamp)
lamp.rotation_euler=Vector((.48,-.72,-1)).to_track_quat('-Z','Y').to_euler()
S.world=bpy.data.worlds.new('日光')
bg=S.world.node_tree.nodes.get('Background');bg.inputs[0].default_value=(.78,.865,1,1);bg.inputs[1].default_value=.72
S.render.engine='CYCLES';S.cycles.samples=14;S.cycles.max_bounces=3;S.cycles.use_denoising=True
pref=bpy.context.preferences.addons['cycles'].preferences
try:
 pref.compute_device_type='OPTIX';pref.refresh_devices()
 if any(d.type=='OPTIX' for d in pref.devices):
  for d in pref.devices:d.use=d.type=='OPTIX'
  S.cycles.device='GPU'
except Exception as e:print(e)
S.render.image_settings.file_format='PNG';S.render.resolution_percentage=100
S.render.resolution_x=2304;S.render.resolution_y=2048
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
S.view_settings.exposure=.15
S.render.filepath='//renders/aerial.png'
S.render.film_transparent=False
S['说明']='米制框架，近似北向在 +Y。编号为建模索引，用途和楼层均待复核。'
for screen in bpy.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   v=a.spaces.active;v.clip_end=4000;v.overlay.show_overlays=False
   v.shading.color_type='MATERIAL';v.shading.show_cavity=True;v.shading.cavity_type='WORLD'
   r=v.region_3d;r.view_distance=596;r.view_rotation=cam.rotation_euler.to_quaternion();r.view_perspective='ORTHO'
bpy.context.view_layer.update()
(P/'data.gz').write_bytes(gzip.compress(json.dumps(web,separators=(',',':'),ensure_ascii=False).encode()))
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'blender/campus-wide.blend'),compress=True,copy=True,relative_remap=False)
for cam1,out,w,h in [(entry,'entrance',1680,1008),(cam,'aerial',2304,2048),(top,'plan',1856,2200),(walk,'gallery',1500,900),(ledview,'dining',1500,900)]:
 S.camera=cam1;S.render.resolution_x=w;S.render.resolution_y=h
 S.render.filepath=str(OUT/(out+'.png'))
 bpy.ops.render.render(write_still=True,scene=S.name)
print('done',len(web),len(rows))
