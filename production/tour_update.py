from pathlib import Path
s=Path('十秒镜头备份/scene.html').read_text('utf8')
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
sub('[[-1,-15.2,1.58,.066,.052,55]', '[[-1,-14.38,1.58,.066,.052,51]')
sub('const u=(origin+time*v/len)%1,p=', 'const u=T.MathUtils.euclideanModulo(origin+time*v/len,1),p=')
sub('function choose(i){',Path('tour.js').read_text('utf8')+'\nfunction choose(i){\n c.style.opacity=""')
sub('if(i===4){time=0;pause(false)}','if(i===4){time=-introLength;drag=null;pause(false)}')
sub('function stopTour(){if(spot===4){spot=0;buttons.forEach((b,i)=>b.classList.toggle(\'active\',!i))}}',"""function stopTour(end=0){
 if(spot!==4)return
 c.style.opacity='';spot=end;buttons.forEach((b,i)=>b.classList.toggle('active',i===end))
}""")
sub('c.onwheel=e=>{cam.fov=', 'c.onwheel=e=>{stopTour();cam.fov=')
a=s.index(' if(spot===4){\n  let t=Math.min(10,time)')
b=s.index(' if(!paused||dirty){',a)
s=s[:a]+""" if(spot===4){
  tourCamera(time,p)
  c.style.opacity=time>-.38&&time<.38?String(ease(Math.abs(time),0,.38)):''
  if(time>=walkEnd)stopTour(3)
 }
"""+s[b:]
Path('scene.html').write_text(s,'utf8')
