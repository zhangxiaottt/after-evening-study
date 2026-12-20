// 散场之前 · optional game layer inside campusWalk. Positions in metres east/south.
game=(()=>{
 const saveKey='afterStudy.game.v1',body=document.body,overlay=$('#overlay')
 const fresh=()=>({stage:0,pages:[],cards:[],seconds:0,best:0,bike:false,sound:true})
 let data=fresh(),title=true,trial=null,tracked=null,velocity=0,crank=0,lastSave=0,toastUntil=0
 let audio,canSave=true,shooting=false
 try{
  const s=JSON.parse(localStorage.getItem(saveKey))
  if(s&&Number.isInteger(s.stage)&&s.stage>=0&&s.stage<=4&&Array.isArray(s.pages)&&Array.isArray(s.cards)&&clear(s.x,s.y))data={...fresh(),...s}
 }catch{canSave=false}
 function save(){
  if(title)return
  Object.assign(data,{x:here[0],y:here[1],yaw,first})
  try{localStorage.setItem(saveKey,JSON.stringify(data));canSave=true}catch{canSave=false}
  lastSave=now
 }
 function toast(t,hold=2.8){$('#result').textContent=t;toastUntil=now+hold}
 function sound(...notes){
  if(!data.sound||!window.AudioContext)return
  audio??=new AudioContext()
  if(audio.state==='suspended')audio.resume()
  notes.forEach((f,i)=>{
   const osc=audio.createOscillator(),vol=audio.createGain(),t=audio.currentTime+i*.105
   osc.frequency.value=f;osc.connect(vol);vol.connect(audio.destination)
   vol.gain.setValueAtTime(.001,t);vol.gain.exponentialRampToValueAtTime(.095,t+.009)
   vol.gain.exponentialRampToValueAtTime(.0001,t+.56);osc.start(t);osc.stop(t+.57)
  })
 }
 const color={gold:0xffb82e,blue:0x26dacb,red:0xff6044}
 const group=(parent=scene)=>{const g=new T.Group();parent.add(g);return g}
 function mesh(parent,geo,c,x=0,y=0,z=0,lit=false){
  const mat=lit?new T.MeshStandardMaterial({color:c,roughness:.65}):new T.MeshBasicMaterial({color:c,side:T.DoubleSide})
  const m=new T.Mesh(geo,mat);m.position.set(x,y,z);parent.add(m);return m
 }
 const box=(parent,c,x,y,z,w,d,h,lit=false)=>mesh(parent,new T.BoxGeometry(w,d,h),c,x,y,z,lit)
 function rod(parent,c,r,a,b){
  const A=new T.Vector3(...a),B=new T.Vector3(...b),delta=B.clone().sub(A)
  const m=mesh(parent,new T.CylinderGeometry(r,r,delta.length(),8),c,0,0,0,true)
  m.position.lerpVectors(A,B,.5);m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),delta.normalize())
  return m
 }
 function bicycle(){
  const root=group(),wheels=[],pedals=[],black=0x202531,paint=0xff5326,steel=0xb5bfca
  for(const y of [-.32,.82]){
   const wheel=group(root);wheel.position.set(0,y,.342);wheels.push(wheel)
   for(const [r,t,c] of [[.316,.026,black],[.284,.012,steel]])
    mesh(wheel,new T.TorusGeometry(r,t,8,36),c,0,0,0,true).rotation.y=PI/2
   for(let i=0;i<7;i++){
    const a=i*PI/7,x=.28*cos(a),z=.28*sin(a)
    rod(wheel,steel,.004,[0,x,z],[0,-x,-z])
   }
   box(wheel,0xffab25,0,.19,0,.025,.055,.024)
  }
  const seat=[0,0,.881],hub=[0,.15,.352],head=[0,.636,.835]
  for(const s of [-1,1]){
   const axle=[s*.055,-.32,.342]
   rod(root,paint,.014,axle,seat);rod(root,paint,.014,axle,hub)
   rod(root,black,.018,[s*.055,.82,.342],head)
   rod(root,black,.023,[s*.16,.54,1.075],[s*.3,.54,1.075])
   const pedal=group(root);pedal.position.set(s*.105,.15,.352);pedals.push(pedal)
   rod(pedal,steel,.013,[0,0,0],[0,.155,0]);box(pedal,black,s*.027,.155,0,.095,.035,.034,true)
  }
  rod(root,paint,.026,hub,seat);rod(root,paint,.029,hub,head);rod(root,paint,.023,[0,.04,.735],head)
  rod(root,steel,.019,head,[0,.54,1.075]);rod(root,steel,.015,[-.24,.54,1.075],[.24,.54,1.075])
  box(root,black,0,.012,.878,.185,.265,.05,true)
  box(root,0xff2820,0,-.128,.841,.101,.027,.047)
  box(root,0xfff3bf,0,.69,.853,.09,.055,.065)
  return {root,wheels,pedals}
 }
 const bike=bicycle()
 function ride(dt,f,r,fast){
  const before=here.slice(),target=clamp(f,-1,1)*(f<0?2:fast?11:7.4)
  const change=dt*(f*velocity<0?12:Math.abs(f)<.06?4.8:6)
  velocity+=clamp(target-velocity,-change,change)
  yaw-=clamp(r,-1,1)*dt*(2.18-.077*Math.abs(velocity))
  const count=Math.ceil(Math.abs(velocity)*dt/.08)
  for(let i=0;i<count;i++){
   const d=velocity*dt/count,x=here[0]-sin(yaw)*d,y=here[1]-cos(yaw)*d
   if(!clear(x,y)){velocity=0;break}
   here=[x,y]
  }
  speed=dt?dist(here,before)/dt:0
  pose(player,...here,yaw,0,dt,now)
 }
 function animateBike(dt){
  const {root,parts}=player
  bike.root.visible=data.bike&&!first
  player.shadow.scale.y=data.bike?1.55:1
  if(!data.bike)return
  if(steps.length)velocity=0
  crank+=dt*speed*1.56*(velocity<0?-1:1)
  const z=ground(...here)
  root.position.z=z+.076;parts.上身.rotation.set(-.11,0,0)
  bike.root.position.copy(root.position);bike.root.position.z=z;bike.root.rotation.z=player.angle
  for(const wheel of bike.wheels)wheel.rotation.x=-crank*1.87
  for(const [i,s] of [-1,1].entries()){
   const a=crank+i*PI,reach=.15+.155*cos(a),drop=.505-.155*sin(a)
   const bend=Math.acos(clamp(hypot(reach,drop)/.833,0,1))
   parts['腿'+s].rotation.x=atan2(reach,drop)+bend
   parts['膝'+s].rotation.x=-2*bend;parts['臂'+s].rotation.x=1.03
   bike.pedals[i].rotation.x=a
  }
 }
 function mount(on){
  cancel();velocity=speed=0;data.bike=on;player.angle=yaw
  pose(player,...here,yaw,0,0,now);animateBike(0)
  $('#cycle').textContent=on?'B　下车':'B　骑车'
  $('#run').textContent=on?'加速':'跑步'
 }
 function toggleBike(){
  if(trial){toast('计时中，暂停菜单可退出挑战');return}
  mount(!data.bike);sound(988,1319);save()
  if(data.bike)toast('前进加速，左右转向，向后刹车')
 }

 const points=[]
 function place(kind,x,y,label,id=0){
  const p=free(x,y,.8),g=group(),c=kind==='card'?color.blue:kind==='track'?color.red:color.gold
  g.position.set(p[0]-196,250-p[1],ground(...p)+.065)
  const hover=group(g),ring=mesh(g,new T.RingGeometry(.76,.84,40),c)
  if(kind==='page'||kind==='card'){
   box(hover,0xfffbde,0,0,0,.52,.045,.38)
   for(const s of [-1,1]){
    box(hover,c,0,s*.024,.067,.45,.006,.17)
    for(let i=0;i<2;i++)box(hover,0x293c54,-.03,s*.024,-.06-.058*i,.36-i*.11,.007,.019)
   }
  }else mesh(hover,new T.OctahedronGeometry(.28),c).scale.z=1.48
  const obj={kind,p,label,id,g,hover,ring,c}
  if(kind==='friend')obj.person=actor(id+1,1)
  points.push(obj);return obj
 }
 const intro=place('friend',257,362,'和班长说句话')
 const pages=[[244,364,'窗下'],[221,365,'连廊转角'],[231,383,'院子南侧']].map(([x,y,t],i)=>place('page',x,y,t,i))
 const dinner=place('friend',285,321,'把留言页送到食堂门前',1)
 const photo=place('photo',195,35,'在北门拍一张毕业照')
 const track=place('track',55,191.5,'操场单圈挑战')
 const cards=[
  [268,383,'南楼晚风','那天谁都没急着回去，书箱在墙边排了好长一队。'],
  [277,341,'食堂灯火','最后一碗面，还是坐在靠窗的老位置。'],
  [197,457,'路的尽头','我们总说，等考完了就来这里散步。'],
  [74,348,'西南拐角','校服的袖口，藏着半行没写完的歌词。'],
  [193,246,'十字路口','骑车的人绕过人群，车铃在身后响了两声。'],
  [194,186,'篮球场边','放学铃都响过了，最后一球还没投出去。'],
  [55,66,'操场北弯','跑完最后一圈，广播里那首歌也刚好唱完。'],
  [204,48,'北门回望','走出这扇门以前，记得回头看一眼。']
 ].map(([x,y,t,line],i)=>({...place('card',x,y,t,i),line}))
 // Mark the bends as well as each straight so the route follows the oval.
 const lap=[[28,181],[16,153],[16,110],[16,68],[28,40],[55,28.5],[82,40],[94,68],[94,110],[94,153],[82,181],[55,191.5]].map(([x,y])=>free(x,y,.8))
 const gates=lap.map(([x,y],i)=>{
  const g=group();g.position.set(x-196,250-y,ground(x,y)+.09)
  const [a,b]=lap[(i+lap.length-1)%lap.length],[u,v]=lap[(i+1)%lap.length]
  g.rotation.z=atan2(a-u,b-v)
  for(const s of [1,-1]){
   box(g,color.gold,5*s,0,1.8,.16,.16,3.6)
   for(let k=0;k<4;k++)box(g,0xfff4bc,5*s,0,.5+k*.8,.17,.17,.31)
  }
  box(g,color.gold,0,0,3.62,10.16,.16,.24)
  mesh(g,new T.RingGeometry(4.8,5,64),color.gold)
  return g
 })
 const available=o=>o.kind==='card'?!data.cards.includes(o.id):o.kind==='page'?data.stage===1&&!data.pages.includes(o.id):
  o===intro?data.stage===0:o===dinner?data.stage===2:o===photo?data.stage>=3:true
 const nearest=list=>list.filter(available).sort((a,b)=>dist(here,a.p)-dist(here,b.p))[0]
 function goal(){
  if(trial)return {p:lap[trial.index],label:'穿过金色标记'}
  return tracked||[intro,nearest(pages),dinner,photo,nearest(cards)||track][data.stage]
 }
 function nearby(){
  return trial?null:nearest(points.filter(q=>dist(here,q.p)<3.4&&between(here,q.p)))
 }
 function close(){
  overlay.hidden=true;body.classList.remove('modal');keys.clear();release()
  document.activeElement?.blur()
 }
 function dialog(badge,heading,text,actions){
  keys.clear();release();velocity=0;save()
  body.classList.add('modal');overlay.hidden=false
  $('#badge').textContent=badge;$('#heading').textContent=heading;$('#story').textContent=text
  const choices=$('#choices');choices.replaceChildren()
  for(const [label,fn] of actions){
   const button=document.createElement('button');button.textContent=label
   if(!choices.childElementCount)button.className='accent'
   button.onclick=()=>{close();fn?.()};choices.append(button)
  }
  choices.firstElementChild.focus({preventScroll:true})
 }
 const format=t=>t.toFixed(2)+' 秒'
 function journal(){
  const actions=[['返回校园']]
  if(!trial&&data.cards.length<8)actions.push(['寻找最近一张',()=>{tracked=nearest(cards);navigate()}])
  if(tracked)actions.push(['跟随主线',()=>{tracked=null;cancel()}])
  dialog('校园明信片　/　'+data.cards.length+' · 8','把校园寄给未来',
   cards.map(o=>data.cards.includes(o.id)?'◆ '+o.label+'　'+o.line:'◇ '+o.label).join('\n\n'),actions)
 }
 function pause(){
  const actions=[['继续游戏'],['明信片',journal]]
  if(trial)actions.push(['退出挑战',()=>{trial=null;cancel();toast('已结束本次计时')}])
  else{
   actions.push(['随手拍',snapshot],['去操场挑战',()=>{tracked=track;navigate()}])
   if(tracked)actions.push(['跟随主线',()=>{tracked=null;cancel()}])
  }
  actions.push([data.sound?'关闭音效':'开启音效',()=>{data.sound=!data.sound;sound(660);save();pause()}],
   ['重新开始',()=>dialog('新游戏','重新开始这个傍晚？','将清除本机的故事进度、明信片和单圈纪录。',[['保留存档',pause],['确认重开',()=>{data=fresh();trial=tracked=null;begin()}]])])
  save()
  dialog('暂停　/　'+(canSave?'进度已保存在本机':'浏览器无法存档'),'散场之前',
   '拖动画面环顾，点附近的同学交谈，点任务卡自动前往。骑车时前后控制车速，左右转向。\n\n金色是主线，青色是明信片，橙红色是操场挑战。\n单圈最好成绩　'+(data.best?format(data.best):'尚未完成'),actions)
 }
 function navigate(){
  if(trial){toast('计时中，请手动骑过金色标记');return}
  const o=goal()
  if(dist(here,o.p)<3.4&&between(here,o.p)){interact();return}
  if(steps.length&&dist(steps.at(-1),o.p)<.1){cancel();return}
  velocity=0;go(o.p)
 }
 function advance(stage){
  data.stage=stage;tracked=null;save();sound(523,659,784)
 }
 function startLap(){
  cancel();tracked=null;mount(true);setFirst(false)
  here=track.p.slice();player.angle=yaw=PI/2;tilt=.13
  trial={time:0,index:0};toast('出发！穿过 12 道金色标记',2);sound(660,880)
 }
 function capture(graduation){
  shooting=graduation?'graduation':'free'
  const destVisible=ring.visible
  ring.visible=false;update(0);render()
  const url=cv.toDataURL('image/jpeg',.92)
  shooting=false;ring.visible=destVisible
  return url
 }
 function preview(url,name){
  const img=new Image();img.src=url;img.alt=name;$('#story').prepend(img)
  const link=document.createElement('a');link.href=url;link.download='散场之前-'+name+'.jpg';link.textContent='保存照片';$('#choices').append(link)
 }
 function snapshot(){
  const url=capture(false)
  dialog('随手拍　/　'+$('#clock').textContent,$('#where').textContent,'照片仅在你选择保存时下载到本机。',[['继续逛逛']])
  preview(url,$('#where').textContent)
 }
 function photograph(){
  mount(false);setFirst(true);yaw=PI;tilt=.064
  const finished=data.stage===4
  advance(4)
  const url=capture(true)
  dialog(finished?'北门　/　留影':'主线完成　/　2024 届','前路漫漫亦灿灿','照片里没有人喊毕业快乐。只有风吹过树梢，和远处一声车铃。\n\n可以继续自由探索，回到北门还能再拍一张。',[['继续逛逛'],['明信片',journal]])
  preview(url,'北门')
 }
 function interact(){
  if(trial)return
  const o=nearby()
  if(!o){navigate();return}
  cancel();velocity=0
  if(tracked===o)tracked=null
  if(o===intro)dialog('南区檐廊　/　班长','等一下，帮我找几页留言吧。','刚才收书箱，一阵风把毕业册吹散了。走廊和院子里还差三页。\n\n等会儿我去食堂门口等你，红字底下见。',[['一起找吧',()=>advance(1)],['我再逛逛']])
  else if(o.kind==='page'){
   data.pages.push(o.id);sound(740,988);save()
   toast(['「下次见，记得还我那支蓝笔。」','「毕业以后也要常打球。」','「祝你去到想去的地方。」'][o.id])
   if(data.pages.length===3)advance(2)
  }else if(o===dinner)dialog('食堂门前　/　班长','这下齐了。','你抬头看，今天屏幕上那行字，刚好七个字。\n\n“前路漫漫亦灿灿。”\n\n毕业册封底还空着。去北门，回头拍一张校园吧。',[['去北门',()=>advance(3)],['等一会儿']])
  else if(o===photo)photograph()
  else if(o===track)dialog('操场　/　骑行计时','再来一圈','从南弯出发，沿跑道依次通过 12 道金色标记。向前加速，左右转向。计时中关闭自动导航。\n\n个人纪录　'+(data.best?format(data.best):'等待你来创造'),[['开始计时',startLap],['先不骑了']])
  else{
   data.cards.push(o.id);sound(523,784,1047);save()
   dialog('收集　/　'+data.cards.length+' · 8',o.label,cards[o.id].line+(data.cards.length===8?'\n\n八张明信片，拼成了最后一个傍晚。':''),[['收好'],['翻看明信片',journal]])
  }
 }
 function begin(){
  title=false;body.classList.remove('title');document.activeElement?.blur()
  start('hall')
  if(data.x!=null){here=[data.x,data.y];yaw=data.yaw;setFirst(data.first)}
  mount(data.bike);update(0);save();sound(523,659,784,1047)
  if(!canSave)toast('浏览器限制了本地存档，本次进度仅在此页有效')
 }
 const play=$('#play')
 play.disabled=false;play.textContent=data.x!=null?'继续游戏　▶':'开始游戏　▶'
 if(data.x!=null)$('#tagline').innerText='毕业前的最后一个傍晚。\n已收集 '+data.cards.length+' / 8 张明信片'
 play.onclick=begin
 $('#menu').onclick=pause;$('#mission').onclick=navigate;$('#journal').onclick=journal
 $('#viewMode').onclick=()=>setFirst(!first);$('#interact').onclick=interact;$('#cycle').onclick=toggleBike
 $('.mapTitle strong').textContent='金 · 主线　青 · 明信片　红 · 挑战'
 addEventListener('pagehide',save)
 document.addEventListener('visibilitychange',()=>{
  if(document.hidden&&!title&&overlay.hidden){mapOpen(false);pause()}
 })
 function key(e){
  if(title){if(e.code==='Enter'&&!e.repeat&&e.target.tagName!=='A'){e.preventDefault();begin()}return true}
  if(!overlay.hidden){
   if(!e.repeat&&e.code==='Escape')close()
   if(!e.repeat&&e.code==='KeyE')$('#choices button').click()
   return true
  }
  if(!$('#mapPanel').hidden&&!['KeyM','Escape'].includes(e.code))return true
  if(e.repeat)return true
  switch(e.code){
   case 'Escape':if(!$('#mapPanel').hidden)mapOpen(false);else pause();break
   case 'KeyE':interact();break
   case 'KeyB':toggleBike();break
   case 'KeyJ':journal();break
   case 'KeyP':if(!trial)snapshot();break
   case 'Space':velocity=0;cancel();break
   default:return false
  }
  e.preventDefault();return true
 }
 // A camera-centred sky keeps the sunset in saved WebGL photographs too.
 const skyMat=new T.ShaderMaterial({
  side:T.BackSide,depthWrite:false,
  uniforms:{dusk:{value:0},seconds:{value:0}},
  vertexShader:`
   varying vec3 dir;
   void main(){
    dir=position;
    gl_Position=projectionMatrix*viewMatrix*vec4(cameraPosition+position,1.);
   }`,
  fragmentShader:`
   varying vec3 dir;
   uniform float dusk,seconds;
   float hash(vec2 p){return fract(sin(dot(p,vec2(43.231,12.97)))*4391.74);}
   float noise(vec2 p){
    vec2 u=fract(p),i=floor(p);
    u=u*u*(3.-2.*u);
    return mix(mix(hash(i),hash(i+vec2(1.,0.)),u.x),
               mix(hash(i+vec2(0.,1.)),hash(i+1.),u.x),u.y);
   }
   void main(){
    vec3 d=normalize(dir);
    vec3 sun=normalize(vec3(-.39,-1.,.155-dusk*.38));
    float r=length(d-sun);
    float h=smoothstep(-.06,.345,d.z);
    vec3 base=mix(vec3(1.,.60,.32),vec3(.155,.077,.155),dusk);
    vec3 top=mix(vec3(.088,.28,.56),vec3(.008,.014,.058),dusk);
    vec3 c=mix(base,top,h);
    vec2 p=d.xy/max(.025,d.z+.02)*vec2(1.8,3.)+seconds*.008;
    float clouds=noise(p)*.64+noise(p*2.1)*.26+noise(p*5.)*.1;
    c=mix(c,mix(vec3(1.,.82,.64),vec3(.14,.12,.21),dusk),smoothstep(.48,.81,clouds)*.55*h);
    c+=vec3(1.,.48,.13)*exp(-6.*r)*(1.-dusk);
    c+=vec3(1.,.87,.57)*(1.-smoothstep(.034,.036,r));
    gl_FragColor=vec4(c,1.);
    #include <colorspace_fragment>
   }`
 })
 const skydome=new T.Mesh(new T.SphereGeometry(870,32,16),skyMat)
 skydome.frustumCulled=false;skydome.renderOrder=-1;scene.add(skydome)
 // Reuse window strips in the Blender export. Group lit panes by floor and bay.
 const dusk=skyMat.uniforms.dusk
 for(const o of scene.children.filter(o=>o.meta)){
  const shader=code=>code.replace('#include <common>',`
   #include <common>
   varying vec3 campusPos;
   uniform float uDusk;
  `)
  o.material.onBeforeCompile=program=>{
   program.uniforms.uDusk=dusk
   program.vertexShader=shader(program.vertexShader).replace('#include <begin_vertex>',`
    #include <begin_vertex>
    campusPos=(modelMatrix*vec4(position,1.)).xyz;
   `)
   program.fragmentShader=shader(program.fragmentShader).replace('#include <emissivemap_fragment>',`
    #include <emissivemap_fragment>
    vec3 ink=vColor.rgb;
    if(ink.r>.97 && ink.g<.04)totalEmissiveRadiance+=vec3(.83,.033,.004);
    if(ink.r>.90 && ink.b>.605 && ink.b<.64 && ink.g>.84 && ink.g<.88)
     totalEmissiveRadiance+=vec3(1.,.86,.52)*uDusk;
    if(ink.r<.10 && ink.b>.066 && ink.b<.19 && ink.g<.16 && ink.b>ink.g && campusPos.z>.9){
     vec2 bay=floor(campusPos.xy/vec2(4.42,6.));
     float room=fract(sin(dot(bay,vec2(13.,93.))+floor(campusPos.z/3.55)*7.)*437.21);
     float lit=smoothstep(.29+room*.76,.34+room*.76,uDusk);
     totalEmissiveRadiance+=mix(vec3(.9,.55,.24),vec3(.78,.78,.58),room)*lit*.76;
    }
   `)
  }
  o.material.needsUpdate=true
 }
 const hemi=scene.children.find(o=>o.isHemisphereLight)
 scene.fog=new T.FogExp2(0xffd4b2,.004)
 const mix=(from,to,t)=>new T.Color(from).lerp(new T.Color(to),t)
 let minute=-1
 function evening(){
  const m=title?1060:Math.min(1215,1060+Math.floor(data.seconds*.34))
  skyMat.uniforms.seconds.value=now
  if(m===minute)return
  minute=m
  const t=(m-1060)/155
  skyMat.uniforms.dusk.value=t
  const horizon=mix(0xffd1a3,0x755371,t)
  scene.fog.color.copy(horizon);scene.fog.density=.00365+.00065*t
  engine.sun.color.copy(mix(0xffd095,0xb4beff,t));engine.sun.intensity=2.28-1.82*t
  hemi.color.copy(mix(0xfff6ef,0x95adf3,t));hemi.groundColor.copy(mix(0xf8d9c7,0x9992c6,t));hemi.intensity=1.84-.55*t
  $('#clock').textContent=Math.floor(m/60)+':'+String(m%60).padStart(2,'0')
 }
 function tickLap(dt){
  trial.time+=dt
  if(dist(here,lap[trial.index])>5)return
  sound(600+trial.index*50)
  if(++trial.index<lap.length)return
  const time=trial.time,record=!data.best||time<data.best
  if(record)data.best=time
  trial=null;velocity=0;sound(784,988,1175,1568)
  dialog('操场　/　单圈完成',record?'新的个人纪录！':'冲线了！','本圈用时　'+format(time)+'\n最快成绩　'+format(data.best),[['自由探索'],['再来一圈',startLap]])
 }
 function put(id,t){const el=$(id);if(el.textContent!==t)el.textContent=t}
 function frame(dt){
  if(!title&&!shooting&&$('#mapPanel').hidden){
   data.seconds+=dt
   if(now-lastSave>3)save()
   if(trial)tickLap(dt)
   const target=steps.length&&goal()
   if(target&&dist(steps.at(-1),target.p)<.1&&dist(here,target.p)<1.96&&between(here,target.p)){
    cancel();velocity=0
    if(target===dinner){yaw=-PI/2;tilt=-.115}
   }
  }
  evening();animateBike(dt)
  if(toastUntil<=now)put('#result','')
  const o=goal(),d=dist(o.p,here),contact=nearby()
  for(const q of points){
   const range=dist(q.p,here)
   q.g.visible=!title&&!trial&&!shooting&&available(q)&&range<95
   if(q.person){
    show(q.person,!title&&!trial&&available(q)&&range>.62&&range<95)
    if(q.person.root.visible)pose(q.person,...q.p,atan2(q.p[0]-here[0],q.p[1]-here[1]),0,dt,now)
   }
   if(!q.g.visible)continue
   q.hover.rotation.z=now*1.5;q.hover.position.z=(q.person?2.4:1.27)+sin(now*2.6)*.12
   q.hover.scale.setScalar(clamp(range/12,1,3));q.ring.scale.setScalar(1+sin(now*3)*.08)
  }
  gates.forEach((g,i)=>{g.visible=trial?.index===i||trial?.index+1===i;g.scale.z=trial?.index===i?1:.45})
  if(title)return
  const headline=trial?'计时挑战　'+trial.index+' / 12':tracked?'支线　/　校园探索':['01　/　檐廊之约','02　/　散落的留言','03　/　红字底下见','04　/　最后一眼','主线完成　/　自由探索'][data.stage]
  put('#chapter',headline)
  put('#objective',trial?format(trial.time):o.kind==='page'?'找回留言页　'+data.pages.length+' / 3':o.kind==='card'?'明信片 · '+o.label:o.label)
  put('#prompt',trial?'沿跑道穿过金色标记':d<3.4?'靠近后按 E 互动':steps.length?'点击任务更改或停止导航':'点击任务自动前往')
  put('#journal','▧　'+data.cards.length+' / 8')
  put('#pace',data.bike?Math.round(speed*3.6)+' km/h':'')
  put('#bearing b',Math.round(d)+' m')
  $('#bearing span').style.transform='rotate('+(yaw-atan2(here[0]-o.p[0],here[1]-o.p[1]))+'rad)'
  $('#interact').hidden=!!trial;$('#cycle').hidden=!!trial
  put('#interact','E　'+(contact?({friend:contact===intro?'交谈':'交还留言',page:'拾起留言',photo:'拍照',track:'挑战',card:'收集'})[contact.kind]:steps.length?'任务导航':'前往任务'))
 }
 function talk(ray){
  const locals=crowd.filter(({o})=>o.root.visible&&o.root.position.distanceTo(player.root.position)<7)
  const friend=points.find(q=>q.person?.root.visible&&dist(q.p,here)<7&&ray.intersectObject(q.person.root,true).length)
  if(friend){
   if(dist(friend.p,here)<3.4&&between(here,friend.p))interact()
   else go(friend.p)
   return true
  }
  const local=locals.find(({o})=>ray.intersectObject(o.root,true).length)
  if(!local)return false
  const {x,y}=local.o.root.position
  if(!visible(...here,x+196,250-y))return false
  cancel()
  const lines=[
   '你毕业册写完了吗？我的还差一页。想写的太多，最后只写了四个字，一路顺风。',
   '一会儿去操场吗？从南边的弯道出发，看看你骑完一圈要多久。',
   '路过食堂的时候记得抬头，今晚那行红字和往常不一样。',
   '听说有人把明信片留在了校园里。地图上青色的点，你看到了吗？',
   '以前只盼着放学铃快响，今天倒希望它再晚一会儿。',
   '去北门之前，给这里拍张照片吧。打开暂停菜单就能拍。'
  ]
  dialog($('#where').textContent+'　/　偶遇','路过的同学',lines[crowd.indexOf(local)%lines.length],[['回头见']])
  return true
 }
 function mapIcons(ctx,mini){
  function dot(p,c,r){
   ctx.beginPath();ctx.arc(...p,r,0,TAU);ctx.fillStyle=c;ctx.fill();ctx.strokeStyle='#193246';ctx.lineWidth=1.2;ctx.stroke()
  }
  if(!trial)for(const o of points)if(available(o))dot(o.p,'#'+o.c.toString(16),mini?3:4)
  if(trial){
   ctx.beginPath();ctx.moveTo(...here)
   for(const p of lap.slice(trial.index))ctx.lineTo(...p)
   ctx.strokeStyle='#b25120';ctx.lineWidth=2;ctx.stroke()
  }
  const p=goal().p
  dot(p,'#ffc340',mini?5:6)
  ctx.strokeStyle='#fff';ctx.lineWidth=1.4;ctx.beginPath();ctx.arc(...p,8.3,0,TAU);ctx.stroke()
 }
 function camera(){
  if(title){
   updateCamera(13+sin(now*.12)*3,281,14,PI,.095)
   engine.lens.fov=innerWidth<innerHeight?62:40
  }else if(shooting==='graduation'){
   updateCamera(here[0]-196,250-here[1],2.2,PI,-.117)
   engine.lens.fov=innerWidth<innerHeight?74:52
  }else if(first)bike.root.visible=false
 }
 return {
  get race(){return !!trial},get riding(){return data.bike},get locked(){return title||!overlay.hidden},
  get frozen(){return !overlay.hidden},talk,key,ride,frame,camera,map:mapIcons,
  state(){return {title,stage:data.stage,pages:data.pages.length,cards:data.cards.length,bike:data.bike,best:data.best,trial,goal:goal().p,near:nearby()?.kind,seconds:data.seconds}}
 }
})()
start('hall')
