import bpy
from mathutils import Vector
from pathlib import Path
s=bpy.context.scene
s.render.resolution_percentage=26
s.cycles.samples=3
s.render.use_compositing=False
for i,(eye,focus) in enumerate([((2,.61,5.4),(-3,-10,.25)),((-1,-13,1.6),(-10,-4,2.13)),((-13.94,-12.7,1.64),(-15.24,-8.46,1.94)),((0,-1,55),(0,-1.1,0))]):
 s.camera.location=eye
 s.camera.rotation_euler=(Vector(focus)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(Path(__file__).parent/('angle'+str(i)+'.png'))
 bpy.ops.render.render(write_still=True)
