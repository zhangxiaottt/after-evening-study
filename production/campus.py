import bpy, math, random, json, gzip, os, base64
from math import sin,cos,pi,tau,sqrt
from mathutils import Vector
from pathlib import Path
D=Path(__file__).resolve().parent
R=random.Random(2024)
rand=R.uniform
pick=R.choice
S=bpy.data.scenes.new("回望 · 培优部 2024")
bpy.context.window.scene=S
S.render.engine='CYCLES'
S.cycles.device='GPU'
S.cycles.samples=32;S.view_settings.exposure=-2.03
S.cycles.max_bounces=3
S.cycles.use_denoising=True
S.render.resolution_x=2560
S.render.resolution_y=1440
S.render.resolution_percentage=100
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
S.world=bpy.data.worlds.new("蓝夜")
S.world.use_nodes=True
S.world.node_tree.nodes.get('Background').inputs[0].default_value=(.015,.036,.077,1)
S.render.filepath=str(D.parent/'灯下.png')
world=dict(meshes=[],materials={},people=[],lights=[])
def collection(name):
 global group
 group=bpy.data.collections.new(name)
 S.collection.children.link(group)
def link(name,data,loc=(0,0,0)):
 ob=bpy.data.objects.new(name,data);group.objects.link(ob);ob.location=loc
 return ob
def frame(x=0,y=0,ang=0):
 global X,Y,A,B
 X=x;Y=y;A=round(cos(ang),8);B=round(sin(ang),8)
frame()
def pt(x,y,z):return (X+A*x-B*y,Y+B*x+A*y,z)
mats={}
def mat(key):
 if key in mats:return mats[key]
 parts=key.split(':'); tex=parts[0] if len(parts[0])!=6 or parts[0] in ['banner'] else None
 c=(parts[2] if len(parts)>2 else 'ffffff') if tex else parts[0];e=float(parts[1]) if len(parts)>1 else 0
 rgb=tuple((int(c[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
 m=bpy.data.materials.new(key);m.diffuse_color=rgb;m.use_nodes=True;n=m.node_tree
 bs=n.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=rgb;bs.inputs['Roughness'].default_value=.64
 bs.inputs['Emission Color'].default_value=rgb;bs.inputs['Emission Strength'].default_value=e*(.44 if tex and e<2 else .18 if e<2 else 1.8 if tex=='signled' else .54 if key in ['fff0c8:6','ebfaff:7'] else 1)
 if tex:
  file=D.parent/'src'/'assets'/(tex+('.jpg' if (D.parent/'src'/'assets'/(tex+'.jpg')).exists() else '.png'))
  im=bpy.data.images.load(str(file),check_existing=True); im.pack()
  t=n.nodes.new('ShaderNodeTexImage');t.image=im;t.location=(-490,240)
  if c=='ffffff':n.links.new(t.outputs[0],bs.inputs['Base Color'])
  else:
   tint=n.nodes.new('ShaderNodeMixRGB');tint.blend_type='MULTIPLY';tint.inputs[0].default_value=1;tint.inputs[2].default_value=rgb
   n.links.new(t.outputs[0],tint.inputs[1]);n.links.new(tint.outputs[0],bs.inputs['Base Color'])
  if e:n.links.new(t.outputs[0],bs.inputs['Emission Color'])
  if tex=='pave':
   b=n.nodes.new('ShaderNodeBump');b.location=(-220,-240);b.inputs['Strength'].default_value=.42;b.inputs['Distance'].default_value=.009
   n.links.new(t.outputs[0],b.inputs['Height']);n.links.new(b.outputs[0],bs.inputs['Normal'])
 m.cycles.emission_sampling='NONE';mats[key]=m;world['materials'][key]=[c,e,tex]
 return m
def start():
 global V,F,M,U
 V=[];F=[];M=[];U=[]
def geom(v,f,m,uv=None):
 i=len(V);V.extend(pt(*a) for a in v);F.extend(tuple(i+j for j in face) for face in f);M.extend([m]*len(f));U.extend(uv or [(0,0)]*len(v))
def finish(name,loc=(0,0,0),angle=0,scale=1,actor=None):
 if not V:return
 me=bpy.data.meshes.new(name);me.from_pydata(V,[],F);me.update()
 keys=list(dict.fromkeys(M));idx={k:i for i,k in enumerate(keys)}
 for k in keys:me.materials.append(mat(k))
 me.polygons.foreach_set('material_index',[idx[k] for k in M])
 uv=me.uv_layers.new()
 uv.data.foreach_set('uv',[c for face in F for j in face for c in U[j]])
 ob=link(name,me,loc);ob.rotation_euler.z=angle;ob.scale=(scale,)*3
 me.calc_loop_triangles()
 world['meshes'].append([name,[round(c,4) for v in me.vertices for c in v.co],[i for t in me.loop_triangles for i in t.vertices],keys,[t.material_index for t in me.loop_triangles],[round(c,4) for pair in U for c in pair] if any(u!=(0,0) for u in U) else None,actor])
 start();return ob
start()
def box(x,y,z,w,d,h,m,a=0):
 geom([(x+u*w*cos(a)/2-v*d*sin(a)/2,y+u*w*sin(a)/2+v*d*cos(a)/2,z+t*h/2) for t in (-1,1) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
def panel(x,y,z,w,h,m):
 geom([(x+w*u/2,y,z+h*v/2) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]],[(0,1,2,3)],m,[(0,0),(1,0),(1,1),(0,1)])
def rod(p,q,r,m,r2=None,n=8):
 p,q=Vector(p),Vector(q);v=(q-p).normalized();a=v.orthogonal().normalized();b=v.cross(a)
 geom([tuple(o+(a*cos(t*tau/n)+b*sin(t*tau/n))*s) for o,s in [(p,r),(q,r if r2==None else r2)] for t in range(n)],[(i,(i+1)%n,(i+1)%n+n,n+i) for i in range(n)]+[tuple(reversed(range(n))),tuple(range(n,n*2))],m)
def light(x,y,z,w,color=(1,.77,.49),r=.45):
 l=bpy.data.lights.new('灯','SPOT' if w>1800 else 'POINT');l.energy=w*(1.19 if w>1800 else .58 if w>400 else .255 if pt(x,y,z)[1]>21 else .055 if z>3.4 else .126);l.color=color;l.shadow_soft_size=r
 if w>1800:
  l.spot_size=math.radians(131);l.spot_blend=.7;l.energy*=.92
 link('灯',l,pt(x,y,z));world['lights'].append([*pt(x,y,z),w,color])
wall='d1cec0';rim='ede9dc';tile='718188';trim='48565f';dark='23333c';metal='95a3a7';wood='925039';warm='fff0c8:6';cool='ebfaff:7'
collection('01 · 人字拼砖院子')
geom([(-45,-44,0),(45,-44,0),(45,46,0),(-45,46,0)],[(0,1,2,3)],'pave',[(0,0),(25,0),(25,25),(0,25)])
for x in (-12.15,12.15):
 box(x,-13,.011,.23,61,.02,trim)
 for i in range(300):box(x,-43+.2*i,.024,.202,.028,.012,dark)
finish('院坪与排水沟')
collection('02 · 二层起跨的连廊')
for i in [1,2,3]:
 z=i*3.61
 box(0,4.5,z-.122,25.3,9,.24,wall)
 for y in [.04,8.96]:
  h0=.276 if y>8 and i==1 else .44
  box(0,y,z-h0/2,25.42,.38,h0,rim)
  box(0,y,z+.48,25.3,.19,.98,tile);box(0,y,z+1.01,25.42,.29,.092,rim)
  for j in range(6):box(0,y-.101,z+.08+j*.148,25.3,.012,.009,'627379')
  for j in range(-24,25):box(j*.52,y-.103,z+.47,.008,.012,.95,'627379')
  for x in [-12.48,-8.32,-4.16,0,4.16,8.32,12.48]:
   if i<3:box(x,y,z+1.75,.414,.46,3.52,wall)
   if i==1 and abs(x) in (4.16,12.48):
    box(x,y,1.73,.57,.61,3.46,wall);box(x,y,.29,.65,.69,.58,trim)
    for h in range(1,11):box(x,y-.308,.3*h,.567,.01,.008,'a4adb0')
    box(x,y,3.25,.76,.76,.28,rim)
 if i<3:
  for x in [-10.4,-2.08,6.24]:
   box(x,2,z+3.33,1.3,.18,.07,cool if x==-2.08 and i==1 else metal)
   if x==-2.08 and i==1:light(x,1.9,z+3.08,92,(.92,.96,1))
 finish('连廊 · '+str(i+1)+'层')
for x in [-12.05,4.65]:
 rod((x,.03,.12),(x,.03,10.8),.067,metal)
 for z in range(1,11):rod((x,.03,z),(x,.03,z+.052),.083,trim)
for x in [-8.32,0,8.32]:
 box(x,4.5,3.336 if x==0 else 3.14,.38,9,.101 if x==0 else .51,wall)
 for y in (1.2,6.9):
  rod((x+1.9,y,3.25),(x+1.9,y,3.38),.21,warm if x!=8.32 else trim)
  if x!=8.32:light(x+1.9,y,2.99,85)

finish('梁、管线与廊灯')
def cam(name,p,q,lens):
 c=bpy.data.cameras.new(name);c.lens=lens;c.clip_end=220;c.clip_start=.03
 o=link(name,c,p);o.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
S.camera=cam('01 · 晚自习以后',(-1,-15.2,1.58),(0,0,2.43),19)
cam('02 · 楼前',(-3,-13,1.56),(-10,-3,2.1),23)
cam('03 · 教室门口',(-14.12,-5.88,1.64),(-15.94,-2.3,2.21),25)
cam('04 · 回望',(2,.57,5.39),(-3,-10,.2),22)
def view():
 bpy.context.view_layer.update()
 for a in bpy.context.screen.areas:
  if a.type=='VIEW_3D':
   sp=a.spaces.active;sp.overlay.show_overlays=False;sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=10
   sp.shading.type='SOLID';sp.shading.color_type='TEXTURE';sp.shading.show_cavity=True
view()
def window(x,y,z,w,h,on,bars=False):
 box(x,y,z,w+.14,.14,h+.13,trim)
 glass=pick(['ffe2a7:1.25','ffedc5:.78','ffedce:1.6','ddfaff:1.1']) if on else pick(['182739','293847','233140'])
 box(x,y-.079,z,w,.04,h,glass)
 for i in range(5):box(x+w*(i/4-.5),y-.12,z,.04,.054,h,metal)
 for j in [-.5,.22,.5]:box(x,y-.12,z+h*j,w,.048,.043,metal)
 box(x,y-.1,z-h/2-.06,w+.25,.32,.091,rim)
 if on:
  for k in range(2):
   box(x+w*(k-.5)*.52,y-.104,z+h*.34,w*.31,.012,.041,cool)
  for k in range(R.randrange(2,6)):
   a=rand(.09,.4);box(x+rand(-w*.42,w*.42),y-.102,z-h*.5+a/2,.17,.01,a,'957b55')
 if bars:
  for i in range(13):box(x+w*(i/12-.5),y-.21,z,.015,.026,h,metal)
def door(x,z,num):
 box(x,3.15,z+1.16,1.35,.19,2.32,trim)
 for s in [-1,1]:
  a=x+s*.301;box(a,3.026,z+1.117,.58,.08,2.2,'657975')
  box(a,2.975,z+1.6,.468,.032,.817,metal);box(a,2.954,z+1.6,.411,.02,.761,'ffdf9b:.6' if num==2 else dark)
  box(a,2.97,z+.578,.46,.04,.83,'485e60');box(a,2.939,z+.578,.41,.03,.78,'647674')
  box(x+s*.094,2.9,z+1.01,.045,.08,.214,metal)
 box(x,3,z+2.585,.96,.11,.348,dark);panel(x,2.939,z+2.585,.914,.306,'sign'+str(num)+':.24')
 if num<=2:
  box(x+.79,2.57,z+2.58,.066,.88,.32,trim)
  frame(-15.18,-27+9*num+2.02,0)
  panel(0,-.035,z+2.58,.82,.307,'sign'+str(num)+':.32')
  frame(-12.6,0,pi/2)
exec((D/'room.py').read_text('utf8'))
for side in [-1,1]:
 collection('03 · 教学楼与培优部' if side<0 else '04 · 办公楼')
 frame(side*12.6,0,-side*pi/2)
 for level in range(4):
  z=3.61*level
  for k in range(6):
   x=-22.5+9*k if side<0 else -13.5+9*k
   if side<0 and k==3:continue
   if level==0 and side<0 and k<3:
    on=R.random()<.18 or k==2
    if k!=2:
     for d in [-.72,2.42]:window(x+d,3.15,1.894,2.48,1.69,on,True)
     start()
    continue
   is41=False
   if is41:room41()
   else:box(x,7.24,z+1.78,9,7.96,3.56,wall if side<0 else 'aba697')
   box(x,1.62,z+.02,9,3.42,.16,'b9b5ad')
   box(x,1.53,z+3.53,9,3.58,.22,rim)
   box(x,3.207,z+.45,9,.12,.88,tile)
   box(x,3.12,z+.138,9,.1,.14,trim)
   num=k if side<0 and k<3 and level==0 else 4
   door(x-3.27,z+.09,num)
   on=R.random()<.18 or num==2
   if not is41:
    for d in [-.72,2.42]:window(x+d,3.15,z+1.894,2.48,1.69,on,level==0)
   for d in [-4.5,0]:
    box(x+d,.12,z+1.81,.44,.456,3.62,wall)
    box(x+d,.12,z+.32,.492,.51,.62,tile)
    box(x+d,1.54,z+3.25,.38,3.52,.41,wall)
   if level>0:
    box(x,.07,z+.51,9,.17,1.03,tile);box(x,.07,z+1.075,9,.24,.107,rim)
    for j in range(6):box(x,-.02,z+.16*j+.06,9,.012,.01,trim)
   if k%2==0:
    rod((x-.34,-.18,z),(x-.34,-.18,z+3.61),.064,metal)
   box(x+2,1.6,z+3.367,1.37,.23,.091,cool if on or (not level and k%2==0) else metal)
   if on or not level:light(x+2,1.56,z+3.13,139 if level==0 else 79,(.92,.96,1))
  finish(('教学楼' if side<0 else '办公楼')+str(level+1)+'层')
frame()
exec((D/'original_wing.py').read_text('utf8'))
collection('05 · 楼梯口与护栏')
for level in range(4):
 z=level*3.61
 box(-16.8,4.48,z+3.49,14.9,9,.23,wall)
 box(-18.4,4.48,z+1.8,.22,9,3.6,tile)
 for x in (-14,-7.14):
  box(x,.05,z+1.8,1.25,.38,3.61,tile)
  box(x-.61,-.16,z+1.8,.15,.16,3.6,rim)
 box(-10.55,.04,z+2.997,6.3,.4,1.23,tile)
 box(-10.55,.04,z+.52,6.3,.4,1.04,tile)
 box(-10.55,.04,z+1.058,6.3,.45,.072,rim)
 if level>0:window(-10.55,.01,z+1.723,5.61,1.23,level==2)
 if level<3:
  for j in range(2):
   yy=2.42+j*4.08
   for i in range(11):
    x=-12.66-.417*(i if not j else 10-i);h=z+(i+11*j+1)*3.61/22
    box(x,yy,h-.11,.43,3.87,.235,'928e82')
    box(x,yy,h,.46,3.88,.039,rim)
    for t in (-1,1):
     y=yy+t*1.84;rod((x,y,h),(x,y,h+.88),.019,metal)
     if i<10:rod((x,y,h+.88),(x+(.417 if j else -.417),y,h+1.044),.045,metal)
  box(-17.66,4.42,z+1.68,1.26,8,.25,wall)
  box(-10.36,4.42,z+.015,4.33,8,.16,tile)
 if level==0:
  box(-13,-.19,2.92,1.29,.07,.415,trim);panel(-13,-.229,2.92,1.26,.38,'sign3:.2')
  light(-11,2.8,2.91,80,(.67,.82,1))
finish('楼梯与灰砖山墙')
rod((-6.97,-.284,.04),(-6.97,-.284,10.85),.08,metal)
box(-10.57,-.56,.085,6.63,1.16,.17,'a6a098')
for i in range(8):rod((-13.67+.9*i,-1,.16),(-13.67+.9*i,-1,1.04),.032,metal)
for h in [.42,.75,1.04]:rod((-13.67,-1,h),(-7.37,-1,h),.033,metal)
finish('不锈钢护栏')
collection('06 · 远处楼影')
for side in [1,-1]:
 frame(1.65 if side==1 else 0,46 if side==1 else -30,0 if side==1 else pi)
 for k in range(5):
  z=k*3.4
  box(0,4,z+1.7,58,8,3.4,'898981');box(0,0,z,58,.52,.19,'ababa2')
  for j in range(-6,7):window(j*4.26,-.02,z+1.8,2.66,1.66,R.random()<.19)
 if side==1:
  for i in range(396):R.random()
 finish('远楼')
frame()
exec((D/'dining.py').read_text('utf8'))
collection('07 · 灯下')
for x,y in [(-5.34,-7.27),(10.7,-20),(8.83,14.6)]:
 box(x,y,.087,.58,.58,.174,'b3a792');box(x,y,.192,.359,.359,.04,trim)
 box(x,y,2.863,.213,.213,5.38,'242935')
 for a in [-1,1]:
  box(x+.34*a,y,5.407,.62,.21,.117,dark);box(x+.41*a,y,5.34,.431,.184,.039,cool)
  for b in [-1,1]:rod((x+.139*a,y+.139*b,.18),(x+.139*a,y+.139*b,.234),.019,metal)
 box(x,y,5.57,.27,.272,.115,metal)
 light(x+.46,y,5.16,2560 if x<0 else 970,(.85,.88,1),.24)
 light(x-.4,y,5.16,555,(.75,.87,1))
finish('方杆路灯')
for x,y in [(-1.82,3.4),(10.3,-9),(-10.5,17)]:
 box(x,y,.14,.8,.78,.28,trim);box(x,y,.76,.28,.28,1.31,dark)
 box(x,y,1.94,.63,.63,1.38,'ffeabd:6')
 for t in (-1,1):
  for j in (-1,1):box(x+.31*t,y+.31*j,1.93,.039,.039,1.37,dark)
 for z in (1.24,2.66):box(x,y,z,.77,.77,.091,trim)
 light(x,y-.52,1.99,102)
finish('暖白灯箱')
for y in (-14,-22):
 for x in [9.2,11.72]:box(x,y,.95,.07,.08,1.9,metal)
 box(10.46,y,1.48,2.84,.142,1.5,trim);box(10.46,y-.083,1.48,2.71,.036,1.38,'ddd8bb')
 panel(10.46,y-.106,1.977,2.64,.359,'bulletin')
 for i in range(6):
  x=9.38+.43*i
  box(x,y-.109,1.315,.377,.017,.728,pick(['d5c69c','e3e1d1','8ca5b4']))
  for j in range(8):box(x,y-.119,1.55-j*.06,rand(.2,.31),.005,.014,trim)
finish('宣传栏')

def loft(rows,m,n=10):
 geom([(x+rx*cos(i*tau/n),y+ry*sin(i*tau/n),z) for z,rx,ry,x,y in rows for i in range(n)],[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(rows)-1) for i in range(n)]+[tuple(reversed(range(n))),tuple(range(n*(len(rows)-1),n*len(rows)))],m)
def oval(x,y,z,w,d,h,m,n=8):
 loft([(z+h*sin(t),w*cos(t),d*cos(t),x,y) for t in [-1.42,-.72,0,.72,1.42]],m,n)
collection('08 · 香樟与花池')
def tuft(x,y,z,r,size,count):
 colors=['476335','809842','435c33','677e40','294e36','35673f','61782b']
 oval(x,y,z,r*.76,r*.69,r*.72,'224b32',7)
 for _ in range(count):
  a=rand(0,tau);v=rand(-1,1);u=sqrt(1-v*v);rr=rand(.59,1.04)*r
  p=Vector((x+rr*u*cos(a),y+rr*u*sin(a),z+v*rr*.87))
  a+=rand(-1.5,1.5);l=rand(.57,1.33)*size
  t=Vector((l*cos(a),l*sin(a),l*rand(-.71,.77)));b=Vector((-l*.41*sin(a),l*.41*cos(a),l*.16))
  geom([p-t,p+b,p+t,p-b],[(0,1,2),(0,2,3)],pick(colors))
for x,y,r in [(-4.11,-.58,.77),(4.14,-.61,.75),(10.6,-2,1.64),(10.7,-17,1.48),(-10.3,-21,1.53),(-7.6,13,1.73),(-10,19,1.4),(10.25,18,1.93),(-5.32,19.5,1.74),(-9.3,-26,1.72),(9.6,-26,1.4)]:
 big=r>1;w=2.18 if big else 1.58;h=.39 if big else .61
 box(x,y,h*.5,w,w,h,wood)
 for k in range(9):
  for j in (-1,1):
   box(x+(k-4)*w/9,y+j*w*.5,h*.5,w/9-.017,.056,h,pick(['86543a','935939','75492f']))
   box(x+j*w*.5,y+(k-4)*w/9,h*.5,.056,w/9-.017,h,'895036')
 for z in [.09,h-.054]:box(x,y,z,w+.092,w+.09,.043,trim)
 box(x,y,h,w-.079,w-.079,.027,'372f23')
 for i in range(9):
  a=tau*i/9;tuft(x+w*.33*cos(a),y+w*.33*sin(a),h+.24,.34,.103,64)
 if big:
  rod((x,y,h),(x+.14,y,3.53),.166,'524233',.077)
  rod((x,y,h),(x+.05,y,1.28),.175,'cac4ac',.151)
  for i in range(11):
   a=i*2.4;b=rand(.23,1)*r;z=rand(3,4.8)
   p=(x+cos(a)*b,y+sin(a)*b,z)
   rod((x+.09,y,rand(1.54,2.93)),p,.071,'544736',.019)
   tuft(*p,r*rand(.57,.94),.212,174)
 else:tuft(x,y,1.21,r,.105,470)
 finish('花木')


exec((D/'finish.py').read_text('utf8'))
collection('09 · 放学的同学')
def student(x,y,a,scale,speed,phase,kind):
 i=len(world['people']);world['people'].append([x,y,a,scale,speed,phase,kind])
 root=link('同学 %02d'%(i+1),None,(x,y,0));root.rotation_euler.z=a;root.scale=(scale,)*3
 root.empty_display_size=.1
 shirt=pick(['f5f6ef','e9ece8','f0eee5'])
 navy=pick(['192036','162334','1b1e2b'])
 pants='536683' if kind==2 else navy
 hair=pick(['201d21','252026','170f15'])
 skin='d49773';pack=pick(['28303b','232536','3d4251','50545c','323041'])
 if kind==0:pack='c5b597'
 if kind==3:shirt,navy=navy,shirt
 pony=kind in [0,1,4]
 def part(name,pivot=(0,0,0),parent=root,rot=0):
  global V
  V=[tuple(Vector(p)-Vector(pivot)) for p in V]
  ob=finish(name,actor=[i,name,list(pivot)])
  ob.parent=parent;ob.location=Vector(pivot)-Vector((0,0,.852) if name.startswith('膝') else (0,0,0));ob.rotation_euler.x=rot
  return ob
 def lat(rows,m):loft([(z,w,d,0,y) for z,w,d,y in rows],m,12)
 lat([(.759,.161,.12,0),(.82,.192,.139,0),(.864,.195,.14,.003),(1.04,.163,.131,.02),(1.238,.218,.128,.034),(1.329,.194,.11,.041),(1.373,.087,.074,.047)],shirt)
 lat([(.77,.177,.132,0),(.824,.195,.144,0)],navy)
 lat([(1.25,.221,.132,.036),(1.325,.201,.115,.041),(1.374,.094,.081,.047)],navy)
 lat([(1.36,.09,.08,.046),(1.47,.076,.071,.052)],skin)
 lat([(1.33,.12,.1,.045),(1.396,.111,.095,.038)],navy)
 rod((0,.139,.83),(0,.17,1.33),.006,navy)
 box(.106,.152,1.199,.046,.013,.041,'982e29')
 lat([(1.403,.055,.067,.092),(1.456,.092,.096,.081),(1.536,.111,.109,.066),(1.61,.098,.104,.057),(1.659,.052,.069,.048)],skin)
 oval(0,.019,1.561,.126,.127,.137,hair,12)
 lat([(1.563,.119,.135,.048),(1.61,.124,.14,.046),(1.683,.085,.094,.039),(1.706,.033,.041,.035)],hair)
 for s in (-1,1):
  oval(s*.107,.056,1.506,.021,.022,.039,skin)
  oval(s*.045,.166,1.521,.013,.009,.008,hair)
  rod((s*.094,.113,1.599),(s*.099,.084,1.499),.024,hair,.009)
 for j in range(-4,5):
  a0=j*.21
  rod((.105*sin(a0),.057+.128*cos(a0),1.599),(.136*sin(a0)+.017,.056+.123*cos(a0),1.548+.018*cos(i+j*2)),.016,hair,.002)
 if i%4==2:
  for a0 in [-1,1]:
   box(a0*.045,.179,1.537,.077,.009,.007,trim)
   rod((a0*.083,.179,1.537),(a0*.111,.062,1.537),.004,trim)
   for j in range(12):
    b0=j*tau/12;b1=(j+1)*tau/12
    rod((a0*.046+.035*cos(b0),.179,1.518+.022*sin(b0)),(a0*.046+.035*cos(b1),.179,1.518+.022*sin(b1)),.003,trim)
 if pony:
  oval(0,-.09,1.54,.05,.07,.061,hair)
  rod((0,-.129,1.55),(0,-.16,1.495),.032,'8c4047')
  rod((0,-.153,1.52),(.041,-.191,1.267),.054,hair,.032)
  oval(.036,-.192,1.31,.053,.057,.107,hair)
 if kind!=1:
  lat([(.828,.127,.066,-.177),(.881,.174,.093,-.18),(1.15,.164,.094,-.17),(1.238,.133,.075,-.154),(1.264,.072,.057,-.141)],pack)
  lat([(.888,.126,.022,-.258),(.917,.14,.042,-.256),(1.046,.132,.037,-.256),(1.066,.104,.024,-.25)],pack)
  box(0,-.292,1.02,.244,.011,.008,trim);box(0,-.296,.965,.06,.011,.034,'d8ccb1')
  for s in (-1,1):
   path=[(s*.112,-.182,1.2),(s*.146,.018,1.356),(s*.148,.131,1.27),(s*.163,.125,1.142),(s*.186,-.036,.928),(s*.124,-.166,.9)]
   for p,q in zip(path,path[1:]):rod(p,q,.024,pack)
  for j in [-1,1]:
   rod((j*.142,-.195,.89),(j*.134,-.206,1.178),.008,trim)
   rod((j*.057,-.177,1.235),(0,-.162,1.314),.011,pack)
   box(j*.08,-.296,1.008,.012,.012,.038,metal)
  for j in range(8):
   a0=pi*j/8;a1=pi*(j+1)/8
   rod((.134*cos(a0),-.255,1.052+.109*sin(a0)),(.134*cos(a1),-.255,1.052+.109*sin(a1)),.005,trim)
  if kind in (0,2):rod((.17,-.159,.928),(.17,-.159,1.107),.032,'94b7bb')
 part('上身')
 for s in [-1,1]:
  t=s*sin(phase)*(.36 if speed else .065)
  xx=s*.105
  rod((xx,0,.853),(xx,0,.447),.105,pants,.077,10)
  oval(xx,0,.452,.078,.081,.087,pants)
  if kind!=2:rod((s*.201,.003,.84),(s*.18,.002,.449),.008,'b2bcc5')
  parent=part('腿'+str(s),(0,0,.852),root,t)
  rod((xx,0,.474),(xx,0,.119),.078,pants,.074,10)
  if kind!=2:rod((s*.18,0,.456),(s*.177,0,.136),.008,'b2bcc5')
  loft([(.019,.076,.131,xx,.05),(.054,.079,.139,xx,.05),(.092,.077,.129,xx,.045),(.143,.066,.074,xx,.002)],'f6f4ed')
  for j in range(3):rod((xx-.046,.066+.02*j,.129-.01*j),(xx+.046,.074+.02*j,.129-.01*j),.004,'c1c4c5')
  loft([(.019,.076,.132,xx,.05),(.037,.078,.139,xx,.05)],'889192')
  part('膝'+str(s),(0,0,.45),parent,-max(0,-s*cos(phase))*.49 if speed else 0)
  xx=s*.217
  oval(xx,.038,1.254,.082,.09,.092,navy)
  rod((xx,.038,1.266),(s*.257,.005,.997),.084,shirt,.066,10)
  rod((s*.257,.005,1.025),(s*.263,.075,.783),.073,shirt,.051,10)
  rod((s*.295,.043,1.269),(s*.32,.012,1.002),.014,navy)
  rod((s*.32,.012,1.002),(s*.311,.074,.792),.012,navy)
  rod((s*.263,.067,.827),(s*.263,.08,.765),.053,navy)
  oval(s*.263,.082,.726,.041,.047,.069,skin)
  if s==1 and kind in [1,4]:
   m='54416c' if kind==1 else 'a73339'
   for j in [-1,1]:
    rod((.272,.077,.732),(.309,.08+j*.122,.565),.012,m)
   oval(.31,.08,.466,.112,.219,.146,m,10)
   box(.413,.076,.466,.015,.171,.064,'dacbd7')
  part('臂'+str(s),(0,.035,1.261),root,-t*.84)
for i,(x,y,a,k,speed) in enumerate([
 (-3.25,-7.99,-1.03,0,1.12),(-2.53,-7.16,-1.03,1,1.12),
 (1.16,-5.74,-.26,2,1.16),(2.03,-5.89,-.26,3,1.16),
 (-8.55,-4.53,-1.34,4,1.27),(-8.92,-5.42,-1.34,3,1.27),
 (-3.11,-.92,-1.3,3,0),(-2.27,-.79,1.95,2,0),(-2.7,-1.66,.09,0,0),
 (1.1,2.62,-.1,4,1.08),(1.89,2.4,-.1,0,1.08),
 (5.1,5.7,.16,2,1.25),(5.78,6,.16,3,1.25),
 (-13.72,-9.1,0,3,1.15),(-14.55,-9.5,0,1,1.15),
 (-1.03,12.1,-.28,3,1.16),(.08,11.8,-.28,1,1.16),
 (8.21,-14,.25,4,1.16),(8.95,-13.8,.25,3,1.16),
 (-5.14,-19,-.24,1,1.09),(-4.28,-19.28,-.24,0,1.09)]):
 student(x,y,a,rand(.926,1.005) if k in [0,1,4] else rand(.985,1.073),speed,rand(0,tau),k)
frame()
view()
g=bpy.data.node_groups.new('夜色 · 灯晕','CompositorNodeTree')
S.compositing_node_group=g
g.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
source=g.nodes.new('CompositorNodeRLayers');source.scene=S;source.location=(-300,0)
bloom=g.nodes.new('CompositorNodeGlare');bloom.inputs['Type'].default_value='Fog Glow'
bloom.inputs['Threshold'].default_value=1.36;bloom.inputs['Strength'].default_value=.46;bloom.inputs['Size'].default_value=.68
out=g.nodes.new('NodeGroupOutput');out.location=(300,0)
g.links.new(source.outputs[0],bloom.inputs[0]);g.links.new(bloom.outputs[0],out.inputs[0])
bpy.context.view_layer.update()
for ob in S.objects:
 if ob.type=='EMPTY' and ob.name.startswith('同学'):
  feet=[child for child in ob.children_recursive if child.name.startswith('膝')]
  ob.location.z=(.104 if ob.location.x<-12.6 else .006)-min((o.matrix_world@v.co).z for o in feet for v in o.data.vertices)
bpy.context.view_layer.update()
with gzip.open(D/'model.gz','wt',encoding='utf8',compresslevel=5) as f:json.dump(world,f,separators=(',',':'),ensure_ascii=False)
bpy.ops.wm.save_as_mainfile(filepath=str(D/'refined.blend'),copy=True,compress=True)


