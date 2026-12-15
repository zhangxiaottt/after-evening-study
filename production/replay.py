from pathlib import Path
s=Path('48秒版备份/scene.html').read_text('utf8')
s=s[:s.index('// Negative times')]+Path('tour.js').read_text('utf8')+'\n'+s[s.index('function choose(i)'):]
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
sub('[-13.94,-12.7,1.65,-.36,.055,65]','[-14.28,-.64,1.677,-2.257,.244,57]')
sub('if(time>=walkEnd)stopTour(3)','if(time>=walkEnd)stopTour(0)')
sub('time>-.38&&time<.38?String(ease(Math.abs(time),0,.38))','time>-.17&&time<.17?String(.15+.85*ease(Math.abs(time),0,.17))')
sub('[-13,-14.2]','[-11.66,-14.2]')
sub('[-13.4,-5.9],[-11.9,-5.12]','[-10.8,-12.91],[-10.5,-6.76]')
sub('[-3.3,-13.3],[-.94,-6]','[-4.34,-13.3],[-3.16,-7],[-1.42,-5.2]')
sub('[-13.72,-9.1]','[-13.93,-9.1]')
sub('[-13.72,-26],[-13.72,-16]','[-13.9,-26],[-13.91,-16]')
sub('[-13.72,-3.3]','[-13.91,-3.3]')
sub('vec3 color=base*(L+col.a);',"""if(w.x< -12.48&&w.y<.03&&w.y> -27.4&&w.z<3.57){
   float dy=mod(w.y+26.4+2.4,4.8)-2.4;
   vec3 tube=vec3(-14.665,w.y-dy,3.365);
   L+=vec3(.062,.055,.047)+lamp(tube,vec3(1.61,1.39,1.17),2.6);
   L+=lamp(tube+vec3(0.,sign(dy)*4.8,0.),vec3(1.1,.97,.8),2.6);
  }
 vec3 color=base*(L+col.a);""")
sub('  let x=clamp(p.x+d*(Math.sin(yaw)*f+Math.cos(yaw)*r),spot===2?-6:-15.21','  let x=clamp(p.x+d*(Math.sin(yaw)*f+Math.cos(yaw)*r),spot===2?-6:-15.93')
sub('   if(x< -6.35&&y> -1.53&&y<9.3)',"""   if(p.x< -12.62&&p.y<0)y=Math.min(y,-.55)
   if(y<0&&y> -25.52&&(y< -2.02||y> -1.46)){
    if(p.x<=-13.48)x=Math.min(x,-13.61)
    else if(p.x>=-12.14)x=Math.max(x,-12.08)
    else y=clamp(y,-2.02,-1.46)
   }
   if(x< -12.5&&y<0){
    for(const desk of [-23.56,-14.56,-5.56])if(Math.abs(y-desk)<.73)x=Math.max(x,-15.52)
   }
   if(x< -6.35&&y> -1.53&&y<9.3&&!(x< -12.5&&y<0))""")
sub('for(let s of [-1,1])for(let i=-6;i<=5;i++)blocks.push([12.52*s,i*4.5,.565])',"""for(let s of [-1,1])for(let i=-6;i<=5;i++)if(s>0||i>=0)blocks.push([12.52*s,i*4.5,.565])
   for(const j of [-25.2,-19.8,-14.4,-9,-3.6])blocks.push([-12.61,j,.54])""")
sub("if(spot!==2)p.z=1.58+(Math.abs(x)>12.7?.1:0)", "if(spot!==2)p.z=1.58+(Math.abs(x)>12.7?.1:0)")
sub('if(!paused)time+=dt','if(!paused)time+=dt')
Path('scene.html').write_text(s,'utf8')
