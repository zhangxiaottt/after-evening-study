from pathlib import Path
p=Path('scene.html')
s=Path('初版备份/scene.html').read_text('utf8')
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
sub('<button>▷ 重走一遍','<button>食堂门前</button><button>▷ 重走一遍')
sub('nav button{padding:0 12px;font-size:12px}','nav button{padding:0 min(1.7vw,10px);font-size:clamp(10px,3vw,12px)}')
sub('-.434,60]]','-.434,60],[.13,12.85,1.61,.247,.092,44]]')
sub('spots[i%3]','spots[i%4]')
sub('i===3){time=0','i===4){time=0')
sub('spot===3','spot===4')
sub('if(i===0||i===1)time=0','if(i===0||i===1)time=0; if(i===3)time=5.25')
sub('cam.fov=f+(cam.aspect<1?14:0)','cam.fov=cam.aspect<1&&i===3?Math.min(100,Math.max(64,360/Math.PI*Math.atan(.61/cam.aspect))):f+(cam.aspect<1?14:0)')
sub('8.49:19','8.49:22.5')
sub('[9,18],[1.2,20]','[10.25,18],[-5.32,19.5]')
sub('7.6,14.6','8.83,14.6')
sub('L+=lamp(vec3(6.1,27.,3.62),vec3(6.,.12,.06),1.5);',"""if(w.y>13.){
  float dx=clamp(w.x,-1.,6.9);
  L+=lamp(vec3(dx,23.3,3.91),vec3(2.2,.043,.012),1.2);
  L+=lamp(vec3(dx,25.,2.92),vec3(7.8,5.5,3.4),1.65);
  L+=lamp(vec3(dx,29.4,3.21),vec3(10.1,7.6,4.8),2.);
  L+=lamp(vec3(dx,33.7,3.4),vec3(8.9,6.3,3.9),2.);
 }
 if(w.x< -15.4&&w.y> -9.3&&w.y<.2){
  L+=lamp(vec3(clamp(w.x,-22.,-17.),clamp(w.y,-7.5,-1.4),2.91),vec3(4.,4.3,4.9),2.);
 }""")
sub('vec3(.029,.052,.107)','vec3(.016,.033,.058)')
sub('vec3(40.,42.,46.)','vec3(57.,57.,58.)')
sub('vec3(6.5,9.,12.)','vec3(8.,10.,12.)')
sub('white*2.3','white*(h<1.?1.95:.73)')
sub('vec3(2.9,2.16,1.42):white*1.85','vec3(1.8,1.51,1.02):white*.6')
sub('vec3(3.6,2.63,1.53)','vec3(2.,1.72,1.25)')
sub('L*=mix(vec3(.99,1.,1.),vec3(.42,.56,.71),smoothstep(1.45,5.,w.z));',"""float yard=1.-smoothstep(11.,20.,w.y);
 L*=mix(vec3(1.),vec3(.23,.32,.41),smoothstep(1.35,4.7,w.z)*yard);
 L*=1.-.27*yard*smoothstep(4.3,10.,distance(w.xy,vec2(-5.,-7.)));
 float grainW=fract(sin(dot(floor(w.xy*88.+w.z*vec2(61.,47.)),vec2(12.9898,78.233)))*43758.5453);
 L*=.95+.1*grainW;""")
sub('mix(.92,.65,smoothstep(-5.,.1,w.y))','mix(.89,.57,smoothstep(-5.,.1,w.y)*yard)')
sub('vec3(.014,.035,.072)','vec3(.008,.018,.035)')
sub('e*(e<2?.37:1)',"e*(t==='signled'?1.38:e<2?(t?.54:.15):e===7?.39:1.)")
sub('gain:{value:.87}','gain:{value:.56}')
sub('[.87,1.58,.48]','[.56,1.18,.34]')
sub('color-.004','color-.0016')
sub('vec3(.0004)','vec3(.00075)')
sub('color+=textureLod(im,v,6.).rgb*.064','color+=textureLod(im,v,6.).rgb*.034')
sub("color+=max(glow-.12,vec3(0.))*.48","color+=max(glow-.105,vec3(0.))*.44")
sub('[[10,-23],[7,-5],[5.1,5.7],[5.7,15],[6.4,23]]','[[10,-23],[7,-5],[5.1,5.7],[5.7,15],[5.74,21],[3.05,27.5],[3.05,32]]')
sub('root.position.z=(root.position.x<-12.66?.105:.004)',"""root.position.z=(root.position.x<-12.66?.105:root.position.x>-2.6&&root.position.x<8.5?.004+.303*T.MathUtils.smoothstep(root.position.y,22.95,24.1):.004)""")
sub('const fade=', 'const fade=') if False else None
sub(',.58,',',.58,') if False else None
sub('const routes=[','const routes=[')
sub('[[','[[')
sub('1.26,','1.26,') if False else None
p.write_text(s,encoding='utf8')
p=Path('package.py');s=p.read_text('utf8').replace("Path('../晚自习以后.html')","Path('refined.html')")
p.write_text(s,'utf8')
p=Path('test.cjs');s=Path('初版备份/test.cjs').read_text('utf8').replace('../晚自习以后.html','refined.html').replace('[1,2,3]','[1,2,3,4]')
p.write_text(s,'utf8')
