import bpy
from pathlib import Path
D=Path(__file__).resolve().parent
frames=sorted((D/'frames41').glob('*.jpg'))
assert len(frames)==417
s=bpy.context.scene
s.view_settings.view_transform='Standard'
s.view_settings.look='None'
s.frame_start=1;s.frame_end=len(frames)
r=s.render;r.resolution_x=1920;r.resolution_y=1080;r.resolution_percentage=100;r.fps=24;r.fps_base=1
r.use_sequencer=True
seq=s.sequence_editor_create()
strip=seq.strips.new_image('回望',str(frames[0]),1,1)
for f in frames[1:]:strip.elements.append(f.name)
strip.frame_final_duration=len(frames)
r.image_settings.media_type='VIDEO'
r.image_settings.file_format='FFMPEG'
r.ffmpeg.format='MPEG4';r.ffmpeg.codec='H264';r.ffmpeg.constant_rate_factor='PERC_LOSSLESS'
r.ffmpeg.audio_codec='NONE'
r.filepath=str(D/'回望.mp4')
bpy.ops.render.render(animation=True)
