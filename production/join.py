from pathlib import Path
def update(p,*changes):
 s=(Path('48秒版备份')/p).read_text('utf8')
 for a,b in changes:
  assert a in s,a
  s=s.replace(a,b)
 Path(p).write_text(s,'utf8')
update('campus.py',
 ('S=bpy.data.scenes.new("前路漫漫亦灿灿 · 培优部 2024")','S=bpy.data.scenes.new("回望 · 培优部 2024")'),
 ("c='ffffff' if tex else parts[0]", "c=(parts[2] if len(parts)>2 else 'ffffff') if tex else parts[0]"),
 ("file=D/(tex+('.jpg' if tex=='pave' else '.png'))","file=D/(tex+('.jpg' if (D/(tex+'.jpg')).exists() else '.png'))"),
 ("  n.links.new(t.outputs[0],bs.inputs['Base Color'])","""  if c=='ffffff':n.links.new(t.outputs[0],bs.inputs['Base Color'])
  else:
   tint=n.nodes.new('ShaderNodeMixRGB');tint.blend_type='MULTIPLY';tint.inputs[0].default_value=1;tint.inputs[2].default_value=rgb
   n.links.new(t.outputs[0],tint.inputs[1]);n.links.new(tint.outputs[0],bs.inputs['Base Color'])"""),
 ("   is41=level==0 and side<0 and k==2","""   if level==0 and side<0 and k<3:
    on=R.random()<.18 or k==2
    if k!=2:
     for d in [-.72,2.42]:window(x+d,3.15,1.894,2.48,1.69,on,True)
     start()
    continue
   is41=False"""),
 ("collection('05 · 楼梯口与护栏')","exec((D/'original_wing.py').read_text('utf8'))\ncollection('05 · 楼梯口与护栏')"),
 ("cam('03 · 教室门口',(-14,-16,1.6),(-15.4,-3,1.61),23)","cam('03 · 教室门口',(-14.12,-5.88,1.64),(-15.94,-2.3,2.21),25)"))
update('finish.py',
 ('  for i in range(15):box(u-4.49','  if side>=0 or u>0:\n   for i in range(15):box(u-4.49'),('  for j in range(5):box(u,.31','   for j in range(5):box(u,.31'),('  for k in range(4):','  for k in range(1 if side<0 and u<0 else 0,4):'))
update('package.py',("Path('bulletin.png')","Path('bulletin.png'),*Path().glob('friend*.jpg'),*Path().glob('friend*.png')"))

