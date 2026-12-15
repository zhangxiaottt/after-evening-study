from pathlib import Path
import bpy
s=bpy.context.scene
D=Path(__file__).parent
assert s.name.startswith('前路漫漫')
assert s.camera.name.startswith('01')
assert all(i.packed_file for i in bpy.data.images if i.source=='FILE')
print(s.name,len(s.objects),s.render.engine,s.cycles.device,s.render.resolution_x,s.render.resolution_y)
s.cycles.samples=28
for name,num in [('灯下新版','01 ·'),('食堂门前','05 ·')]:
 s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(num))
 s.render.filepath=str(D/(name+'.png'))
 bpy.ops.render.render(write_still=True)
