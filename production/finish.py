collection('11 · 院落细部')
state=R.getstate()
R.seed(1419)
for s in [1]:
 for k in range(3):
  z=k*3.61
  for j in range(24):
   x=-12.2+1.043*j
   box(x,4.54,z+3.358,.018,8.56,.015,'8b8b81')
  for y in (1.14,7.1):
   box(0,y,z+3.333,24.8,.051,.042,metal)
  if k==0:
   for x in [-4.16,4.16]:
    for y in [-.15,8.78]:
     for zz in [.14,.56,3.12]:
      box(x,y+.166,zz,.668,.71,.054,'596574')
     for j in range(8):
      box(x,y-.167,.82+.285*j,.58,.021,.012,'9a9a92')
  for x in [-8.32,-4.16,0,4.16,8.32]:
   z0=z+3.61
   if k<2:
    for y in [0,8.94]:
     box(x,y+.04,z0+3.251,.683,.501,.19,'c3bcaa')
     box(x,y+.04,z0+1.136,.468,.469,.091,metal)
   for t in [-1,1]:
    box(x+t*.101,-.12,z0+.486,.012,.022,.932,'91a0a4')
 if s==1:continue
 finish('板缝与桥下管槽')
finish('柱脚、压顶与分缝')
for x,y in [(-5.34,-7.27),(10.7,-20),(8.83,14.6)]:
 box(x,y-.114,.68,.134,.018,.33,'454b52')
 for t in [-1,1]:
  rod((x,y-.138,.68+t*.123),(x,y-.115,.68+t*.123),.011,metal)
  for a in range(8):
   box(x+t*(.232+a*.053),y,5.487,.023,.191,.053,trim)
  for a in [-1,1]:
   rod((x+t*.14,y+a*.14,.218),(x+t*.14,y+a*.14,.236),.032,trim,n=6)
   box(x+t*.4,y+a*.093,5.362,.468,.012,.042,metal)
for x,y in [(-1.82,3.4),(10.3,-9),(-10.5,17)]:
 for z in [1.398,2.5]:box(x,y,z,.646,.646,.024,'805c35')
 for t in [-1,1]:
  for j in range(-2,3):box(x+j*.104,y+t*.317,1.35,.011,.02,.19,'a47746')
 box(x,y,2.737,.66,.66,.079,trim)
 rod((x,y,2.756),(x,y,2.87),.106,'6a5139',.016)
finish('路灯散热片、灯箱格栅')
for side in [-1,1]:
 frame(side*12.6,0,-side*pi/2)
 for u in [-22.5,-13.5,-4.5,4.5,13.5]:
  if side<0 and u==4.5:continue
  if side>=0 or u>0:
   for i in range(15):box(u-4.49+.60*i,1.61,.101,.009,3,.004,'797e7c')
   for j in range(5):box(u,.31+.6*j,.101,8.99,.009,.004,'8e8c84')
  for z in [3.61,7.22]:
   a=u-1.75
   box(a,2.913,z+2.795,1.04,.5,.527,'c5c8ba')
   rod((a-.171,2.64,z+2.786),(a-.171,2.666,z+2.786),.217,'52616a',n=16)
   for j in range(-6,7):
    box(a-.171,2.626,z+2.786+j*.032,.44,.022,.011,metal)
    box(a+.307,2.637,z+2.786+j*.031,.22,.022,.008,trim)
   for j in [-1,1]:box(a+j*.386,2.87,z+2.517,.038,.627,.043,trim)
   rod((a+.493,2.84,z+2.712),(a+.773,3.21,z+2.4),.031,rim)
  for k in range(1 if side<0 and u<0 else 0,4):
   z=k*3.61
   for t in [-1,1]:
    box(u+2,1.6+t*.104,z+3.324,1.427,.035,.068,metal)
    box(u+2+t*.688,1.6,z+3.321,.052,.243,.066,trim)
   for y in [.96,2.46]:box(u,y,z+3.413,9,.027,.014,'95958c')
 finish('走廊铺砖、灯槽和空调外机')
frame()
# curled leaves with a central vein
for k in range(457):
 x,y=pick([(-4.16,-.6),(4.16,-.6),(10,-2),(-6,-9),(9,-17),(-6,16),(9,19),(-11,-16),(11,-8)])
 x+=R.gauss(0,2.31);y+=R.gauss(0,2.6)
 if abs(x)>12:continue
 a=rand(0,tau);d=Vector((cos(a),sin(a),0));n=Vector((-sin(a),cos(a),0));h=Vector((0,0,1))
 p=Vector((x,y,.005));r=rand(.032,.097)
 m=pick(['a46e31','87542a','c69745','ad8636','986032','927635'])
 geom([p-r*d,p+d*r+h*.014,p+n*.42*r,p-n*.42*r,p+h*.014],[(0,3,4),(4,3,1),(1,2,4),(4,2,0)],m)
 if k%3==1:rod(p-d*r*1.23,p+h*.014,.0018,'e0b06a',n=4)
finish('砖缝间的落叶')
# Flower beds
for x,y in [(-4.11,-.58),(4.14,-.61),(10.6,-2),(-5.32,19.5),(10.25,18)]:
 for k in range(120):
  t=rand(0,tau);u=rand(.49,.71);z=rand(.71,1.02)
  p=Vector((x+u*cos(t),y+u*sin(t),z))
  q=p+Vector((.18*cos(t),.18*sin(t),rand(.09,.36)))
  v=Vector((-.036*sin(t),.036*cos(t),.024))
  geom([p,(p+q)*.5+v,q,(p+q)*.5-v],[(0,1,2),(0,2,3)],pick(['68783c','385e37','97a952']))
  if k%8==1:oval(*q,.033,.035,.027,pick(['d7823c','e4ad48','d0684c']),5)
finish('花池 · 新叶与小花')
R.setstate(state)
