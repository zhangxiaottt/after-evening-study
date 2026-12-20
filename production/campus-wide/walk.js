// Coordinates used for walking match the building table: east, south, metres.
async function campusWalk(T,scene,cv,updateCamera,openView,render,engine) {
 let game=null
 const encoded='WALK_DATA'
 const payload=await new Response(new Blob([Uint8Array.from(atob(encoded),c=>c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream('gzip'))).json()
 const grid=Uint8Array.from(atob(payload.grid),c=>c.charCodeAt(0))
 const $=s=>document.querySelector(s),{sin,cos,atan2,hypot,PI}=Math
 const clamp=T.MathUtils.clamp,TAU=2*PI
 const cell=(x,y)=>grid[Math.floor(4*y)*1600+Math.floor(4*(x+4))]
 const clear=(x,y)=>x>1.6&&x<389.4&&y>21.95&&y<483.2&&cell(x,y)<128
 const ground=(x,y)=>(cell(x,y)&127)*.01
 const visible=(x,y,X,Y)=>{
  const n=Math.ceil(hypot(X-x,Y-y)*8)
  for(let i=1;i<=n;i++)if(!clear(x+(X-x)*i/n,y+(Y-y)*i/n))return false
  return true
 }
 const between=(a,b)=>visible(a[0],a[1],b[0],b[1])
 const dist=(a,b)=>hypot(a[0]-b[0],a[1]-b[1])
 function free(x,y,margin=0){
  const test=(X,Y)=>clear(X,Y)&&(!margin||clear(X-margin,Y)&&clear(X+margin,Y)&&clear(X,Y-margin)&&clear(X,Y+margin))
  if(test(x,y))return [x,y]
  for(let r=.5;r<=25;r+=.5)for(let k=0;k<40;k++){
   const X=x+cos(k*TAU/40)*r,Y=y+sin(k*TAU/40)*r
   if(test(X,Y))return [X,Y]
  }
  return null
 }
 // Precompute the four connecting edges of a one-metre routing grid. Exact
 // short segments use the finer collision map, including courtyard columns.
 const edges=new Uint8Array(200000),offsets=[1,-1,400,-400]
 const point=i=>[i%400,Math.floor(i/400)]
 for(let y=22;y<484;y++)for(let x=2;x<390;x++){
  if(!clear(x,y))continue
  let i=y*400+x
  if(visible(x,y,x+1,y)){edges[i]|=1;edges[i+1]|=2}
  if(visible(x,y,x,y+1)){edges[i]|=4;edges[i+400]|=8}
 }
 function anchor(p){
  let best=-1,d=Infinity
  for(let y=Math.round(p[1])-2;y<=p[1]+2;y++)for(let x=Math.round(p[0])-2;x<=p[0]+2;x++){
   const i=400*y+x
   if(!edges[i])continue
   const q=point(i),delta=dist(p,q)
   if(delta<d&&between(p,q)){best=i;d=delta}
  }
  return best
 }
 const prev=new Int32Array(edges.length),queue=new Int32Array(edges.length)
 function route(a,b){
  if(!a||!b)return []
  if(between(a,b))return [a,b]
  let start=anchor(a),end=anchor(b)
  if(start<0||end<0)return []
  prev.fill(-1);prev[start]=start;queue[0]=start
  for(let i=0,n=1;i<n&&prev[end]<0;i++){
   const at=queue[i]
   for(let k=0;k<4;k++)if(edges[at]&(1<<k)){
    const next=at+offsets[k]
    if(prev[next]===-1){prev[next]=at;queue[n++]=next}
   }
  }
  if(prev[end]===-1)return []
  const path=[b]
  for(let j=end;j!==start;j=prev[j])path.push(point(j))
  path.push(point(start),a);path.reverse()
  const result=[a]
  for(let i=0;i<path.length-1;){
   let j=i+1
   while(j+1<path.length&&between(path[i],path[j+1]))j++
   if(dist(result.at(-1),path[j])>.01)result.push(path[j])
   i=j
  }
  return result
 }

 // Share the original night-walk geometry between all students. Limb meshes
 // use hip and shoulder pivots, with a second hinge at each knee.
 const cloth=new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:.92})
 const models=payload.models.map(parts=>parts.map(([name,verts,tri,keys,mi,pivot])=>{
  const g=new T.BufferGeometry(),v=new Float32Array(tri.length*3),c=new Float32Array(v.length)
  const colors=keys.map(k=>new T.Color('#'+k))
  tri.forEach((k,i)=>{
   v[i*3]=verts[3*k];v[i*3+1]=verts[3*k+1];v[i*3+2]=verts[3*k+2]
   colors[mi[Math.floor(i/3)]].toArray(c,i*3)
  })
  g.setAttribute('position',new T.BufferAttribute(v,3))
  g.setAttribute('color',new T.BufferAttribute(c,3));g.computeVertexNormals()
  return {name,g,pivot}
 }))
 const soft=document.createElement('canvas');soft.width=soft.height=64
 const ctx=soft.getContext('2d'),gradient=ctx.createRadialGradient(32,32,0,32,32,32)
 gradient.addColorStop(0,'#21262bcc');gradient.addColorStop(.5,'#21262b68');gradient.addColorStop(1,'#21262b00')
 ctx.fillStyle=gradient;ctx.fillRect(0,0,64,64)
 const shadowMat=new T.MeshBasicMaterial({map:new T.CanvasTexture(soft),transparent:true,depthWrite:false})
 const shadowGeo=new T.PlaneGeometry(1.13,1.55)
 function actor(id,scale){
  const root=new T.Group(),parts={},shadow=new T.Mesh(shadowGeo,shadowMat)
  scene.add(root,shadow);root.scale.setScalar(scale)
  for(const {name,g,pivot} of models[id]){
   const m=parts[name]=new T.Mesh(g,cloth)
   m.position.set(...pivot);m.receiveShadow=true
   if(name.startsWith('膝')){m.position.z-=.852;parts['腿'+name.slice(1)].add(m)}
   else root.add(m)
  }
  return {root,parts,shadow,scale,angle:0,phase:0}
 }
 function turn(from,to,speed){return from+atan2(sin(to-from),cos(to-from))*speed}
 function pose(o,x,y,angle,pace,dt,now){
  const {root,shadow,scale,parts}=o
  const run=clamp((pace-2)/2,0,1),amount=Math.min(1,pace/.85)
  o.phase+=dt*pace*(4.64-run*1.93)/scale
  const swing=sin(o.phase)*(.393+.25*run)*amount
  let foot=1
  for(const s of [-1,1]){
   const flex=Math.max(0,s*cos(o.phase)),knee=-(.67+.52*run)*flex*flex*amount,thigh=s*swing-.58*knee
   parts['腿'+s].rotation.x=thigh;parts['膝'+s].rotation.x=knee
   parts['臂'+s].rotation.x=-s*swing*1.07+.035*sin(now*1.8)*(1-amount)
   const a=thigh+knee
   foot=Math.min(foot,.852-.402*cos(thigh)-.431*cos(a)+.05*sin(a)-.131*Math.abs(sin(a)))
  }
  parts.上身.rotation.z=.073*sin(o.phase)*amount
  parts.上身.rotation.x=-.045*run
  root.rotation.z=o.angle=turn(o.angle,angle,1-Math.exp(-dt*13))
  const z=ground(x,y)
  root.position.set(x-196,250-y,z-foot*scale+.006*(1-amount)*sin(now*2))
  shadow.position.set(x-195.93,249.94-y,z+.022)
 }
 function show(o,yes){o.root.visible=o.shadow.visible=yes}
 const player=actor(0,1)
 show(player,false)
 const crowd=[]
 // Place small groups on closed circuits. Every leg is checked against walls.
 function circuit(points,count,pace,phase,style=0){
  const via=points.map(([x,y])=>free(x,y,.4))
  const legs=[]
  let length=0
  for(let i=0;i<via.length;i++){
   const path=route(via[i],via[(i+1)%via.length])
   if(!path.length)throw Error('Unreachable student route '+i+' '+points[i])
   for(let j=1;j<path.length;j++){
    const [x,y]=path[j-1],[X,Y]=path[j],d=hypot(X-x,Y-y)
    if(d<.005)continue
    legs.push({x,y,dx:(X-x)/d,dy:(Y-y)/d,start:length,end:length+d});length+=d
   }
  }
  for(let k=0;k<count;k++){
   const o=actor((k+style)%4,.947+.018*((k*7+style)%6))
   o.phase=1.78*k+phase
   const base=length*k/count+phase
   crowd.push({o,legs,length,base,speed:pace})
  }
 }
 for(const gap of [0,1.07]){
  circuit([[187-gap,28],[187-gap,58],[203+gap,58],[203+gap,28]],5,1.18,4+gap*.41,1+Math.round(gap))
  circuit([[269,363+gap],[224,363+gap],[195,366+gap],[195,383+gap],[268,383+gap]],7,1.27,8+gap*.34,Math.round(gap))
  circuit([[285+gap,293],[285+gap,349],[277-gap,349],[277-gap,293]],6,1.21,25+gap*.45,2+Math.round(gap))
 }
 circuit([[194,110],[194,230],[200,230],[200,110]],10,1.43,8)
 circuit([[110,40],[110,245],[279,245],[279,110],[110,110]],13,1.35,45,1)
 circuit([[197,340],[197,410],[201,410],[201,340]],6,1.18,4,3)
 circuit([[108,257],[280,257],[280,458],[110,458]],14,1.48,36,3)
 circuit([[74,369],[74,348],[101,345],[101,417],[58,417],[58,370]],5,1.3,9)
 for(let j=0;j<2;j++){
  const p=[],radius=39+j*2
  for(let a=0;a<=20;a++)p.push([55+radius*cos(a*PI/20),152.5+radius*sin(a*PI/20)])
  for(let a=0;a<=20;a++)p.push([55-radius*cos(a*PI/20),67.5-radius*sin(a*PI/20)])
  circuit(p,6,2.85+j*.26,15+j*4,1)
 }
 circuit([[40,145],[42,83],[68,83],[62,145]],5,2.54,8,1)

 const starts={entry:[187,31,PI+.19],hall:[268,363,PI/2],dining:[277,321,-PI/2],pitch:[46,175,0],south:[197,366,PI],north:[194,160,0]}
 const keys=new Set(),stick=$('#stick'),knob=$('#knob'),pad={x:0,y:0,id:null}
 const map=$('#walkMap'),mc=map.getContext('2d'),mini=$('#mini'),miniCtx=mini.getContext('2d')
 const atlas=document.createElement('canvas');atlas.width=800;atlas.height=1000
 const pen=atlas.getContext('2d');pen.scale(2,2)
 function rect(x,y,w,h,color){pen.fillStyle=color;pen.fillRect(x-w/2,y-h/2,w,h)}
 rect(200,250,400,500,'#ece7da')
 for(const [x,y,w,h] of [[195,252,14,454],[110,250,9,450],[282,250,9,450],[196,246,380,10],[195,110,165,7],[195,181,165,7],[195,465,165,7],[195,45,380,8],[333,356,100,8],[333,400,100,8]])rect(x,y,w,h,'#fffef7')
 for(const [x,y,w,h] of [[55,110,88,174],[29,373,44,97]]){
  pen.fillStyle='#c38163';pen.beginPath();pen.roundRect(x-w/2,y-h/2,w,h,w/2);pen.fill()
  pen.fillStyle='#91ad82';pen.beginPath();pen.roundRect(x-w/2+6,y-h/2+6,w-12,h-12,w/2);pen.fill()
 }
 for(const [x,y,w,h] of [[150,130,64,35],[242,136,65,52],[335,256,78,25],[155,376,44,23],[243,376,44,23],[45,222,80,32],[195,202,145,35]])rect(x,y,w,h,'#b6c9a6')
 for(const b of scene.children.filter(o=>o.meta)){
  rect(b.pt.x+196,250-b.pt.y,b.meta.轮廓宽度,b.meta.轮廓进深,'#8e9c99')
 }
 pen.fillStyle='#1d3b34';pen.font='bold 13px sans-serif';pen.textAlign='center'
 for(const [x,y,label] of [[195,14,'北门'],[55,118,'操场'],[196,145,'北区'],[197,379,'南区'],[337,326,'食堂'],[52,317,'西南区'],[198,218,'篮球场']])pen.fillText(label,x,y)
 const ring=new T.Mesh(new T.RingGeometry(.31,.41,36),new T.MeshBasicMaterial({color:0xf2aa36,side:T.DoubleSide}))
 scene.add(ring);ring.visible=false
 let active=false,first=false,running=false,paused=false,here=[0,0],yaw=0,tilt=.15,zoom=4.25,steps=[],speed=0
 let now=0,acc=0,last=performance.now(),mode='all',viewBefore='all',statusUntil=0
 function message(str){
  $('#notice').textContent=str;statusUntil=performance.now()+2500
 }
 function mapOpen(open){
  if(open&&game?.locked)return
  $('#mapPanel').hidden=!open
  keys.clear();release();speed=0
 }
 function drawMap(){
  const [x,y]=here
  for(const ctx of $('#mapPanel').hidden?[miniCtx]:[miniCtx,mc]){
   const m=ctx===miniCtx
   ctx.save()
   ctx.fillStyle='#d2dfce';ctx.fillRect(0,0,ctx.canvas.width,ctx.canvas.height)
   if(m){ctx.translate(120,120);ctx.scale(2.25,2.25);ctx.translate(-x,-y)}
   else ctx.scale(2,2)
   ctx.drawImage(atlas,0,0,400,500)
   if(steps.length){
    ctx.beginPath();ctx.moveTo(x,y);for(const p of steps)ctx.lineTo(...p)
    ctx.strokeStyle='#bf6418';ctx.lineWidth=2.7;ctx.stroke()
    ctx.fillStyle='#bf6418';ctx.beginPath();ctx.arc(...steps.at(-1),5,0,TAU);ctx.fill()
   }
   game?.map(ctx,m,x,y)
   ctx.translate(x,y);ctx.rotate(-yaw)
   ctx.beginPath();ctx.moveTo(0,-8);ctx.lineTo(5.9,6);ctx.lineTo(0,3.8);ctx.lineTo(-5.9,6);ctx.closePath()
   ctx.fillStyle='#145349';ctx.strokeStyle='white';ctx.lineWidth=1.3;ctx.fill();ctx.stroke();ctx.restore()
  }
 }
 function go(dest){
  if(game?.race)return
  const path=route(here,dest)
  if(path.length<2){message('这里走不到，请选择附近的空地');return}
  steps=path.slice(1)
  ring.position.set(dest[0]-196,250-dest[1],ground(...dest)+.045)
  ring.visible=true
  message('已选好路线，按方向键可接手')
 }
 function cancel(){steps=[];ring.visible=false;statusUntil=0;$('#notice').textContent=''}
 function tap(x,y,camera){
  if(!active||game?.locked||game?.race)return
  const ray=new T.Raycaster()
  ray.setFromCamera(new T.Vector2(x/innerWidth*2-1,1-y/innerHeight*2),camera)
  if(game?.talk(ray))return
  const v=ray.ray.direction,o=ray.ray.origin
  if(v.z>-.025){message('点脚下的路面，或打开地图选地点');return}
  const d=(ground(...here)-o.z)/v.z
  const X=196+o.x+d*v.x,Y=250-o.y-d*v.y
  if(!visible(...here,X,Y)&&hypot(X-here[0],Y-here[1])>65){message('远处地点可以在地图上选择');return}
  go(free(X,Y))
 }
 function setFirst(value){
  first=value;$('#perspective').textContent=first?'第三人称':'第一人称'
 }
 function start(key,building){
  if(!active)viewBefore=key
  active=true;mode='walk';keys.clear();release();cancel()
  document.body.classList.add('walking','close')
  const preset=building?.meta.编号==='S10'?'dining':building?.meta.编号==='N16'?'entry':null
  const [x,y,a]=starts[preset||key]||starts.hall
  here=free(x,y,.5);yaw=a
  if(building&&!preset){
   const X=building.pt.x+196,Y=250-building.pt.y
   const D=building.meta.轮廓进深/2+6
   for(const s of [Y>450?-1:1,Y>450?1:-1]){
    const p=free(X,Y+s*D,.45)
    if(p&&dist(p,[X,Y+s*D])<4){here=p;yaw=atan2(p[0]-X,p[1]-Y);break}
   }
  }
  player.angle=yaw;tilt=.125;speed=0;zoom=4.25;setFirst(false)
  mapOpen(false);updatePeople(0);update(0);render()
 }
 function stop(){
  if(!active)return
  keys.clear();release();cancel();mapOpen(false);show(player,false);active=false
  document.body.classList.remove('walking')
  openView(viewBefore)
 }
 function release(){pad.x=pad.y=0;pad.id=null;knob.style.transform=''}
 function toggleRun(){
  running=!running;$('#run').classList.toggle('on',running);$('#run').setAttribute('aria-pressed',String(running))
 }
 function move(dt){
  const key=(...codes)=>codes.some(k=>keys.has(k))?1:0
  const fast=running||key('ShiftLeft','ShiftRight')
  const f=key('KeyW','ArrowUp')-key('KeyS','ArrowDown')-pad.y
  const r=key('KeyD','ArrowRight')-key('KeyA','ArrowLeft')+pad.x
  if(game?.riding&&steps.length&&hypot(f,r)>.07)cancel()
  if(game?.riding&&!steps.length){game.ride(dt,f,r,fast);return}
  const mag=hypot(f,r),auto=steps.length>0&&mag<.07
  let dx=0,dy=0,limit=1
  if(auto){
   const [X,Y]=steps[0];limit=dist(here,steps[0])
   dx=(X-here[0])/Math.max(.001,limit);dy=(Y-here[1])/Math.max(.001,limit)
   yaw=turn(yaw,atan2(-dx,-dy),1-Math.exp(-dt*4))
  }else if(mag>.07){
   cancel();dx=(r*cos(yaw)-f*sin(yaw))/Math.max(1,mag)
   dy=(-f*cos(yaw)-r*sin(yaw))/Math.max(1,mag)
  }
  const old=here.slice(),amount=Math.min(limit,dt*(game?.riding?8:fast?4.55:1.85))
  const travel=Math.ceil(amount/.085)
  for(let i=0;i<travel;i++){
   const x=here[0]+dx*amount/travel,y=here[1]+dy*amount/travel
   if(clear(x,y)){here[0]=x;here[1]=y}
   else if(clear(x,here[1]))here[0]=x
   else if(clear(here[0],y))here[1]=y
  }
  const delta=dist(old,here)
  speed=dt>0?delta/dt:0
  if(auto&&dist(here,steps[0])<.035){
   here=steps.shift().slice()
   if(!steps.length){cancel();message('到了')}
  }else if(auto&&dt>0&&!delta){cancel();message('前面有障碍，换个方向试试')}
  pose(player,...here,delta>.0001?atan2(old[0]-here[0],old[1]-here[1]):player.angle,speed,dt,now)
 }
 function update(dt){
  if(!active)return
  if($('#mapPanel').hidden&&!game?.locked)move(dt)
  game?.frame(dt)
  const [x,y]=here,z=ground(x,y)
  let d=0
  if(!first)for(let t=.12;t<=zoom+(game?.riding?1:0);t+=.12){
   if(!clear(x+t*sin(yaw),y+t*cos(yaw)))break
   d=t
  }
  show(player,!first&&d>1.04)
  // Grid +Y points south. Camera +Y points north, so invert its offset.
  const height=first||d<1.04?1.61:1.55+d*(.205+tilt*.52)
  updateCamera(x-196+d*sin(yaw),250-y-d*cos(yaw),z+height,yaw,first?tilt-.085:tilt+.13)
  game?.camera()
  drawMap()
  const location=y<60?'北门广场':x<105?(y<240?'田径场':'西南区'):x>286?(y>288&&y<354?'食堂门前':'生活区'):y<239?(y>180?'篮球场':'北区教学楼'):y<273?'校园中路':'南区教学楼'
  if($('#where').textContent!==location)$('#where').textContent=location
  const note=$('#notice')
  if(performance.now()>=statusUntil){
   const desc=steps.length?(game?.riding?'自动骑行 · 点击停止':'自动行走 · 点击停止'):''
   if(note.textContent!==desc)note.textContent=desc
  }
 }

 function updatePeople(dt){
  const orthographic=!active&&!['entry','hall','pitch','dining'].includes(mode)
  for(const {o,legs,length,base,speed:v} of crowd){
   const progress=(base+now*v)%length
   const leg=legs.find(l=>l.end>progress)||legs[0]
   let x=leg.x+(progress-leg.start)*leg.dx,y=leg.y+(progress-leg.start)*leg.dy
   const distance=active?hypot(x-here[0],y-here[1]):55
   // Ease to one side when meeting a student coming the other way.
   const side=(x-here[0])*leg.dy-(y-here[1])*leg.dx
   const target=active&&distance<2.8&&Math.abs(side)<.84?(side>=0?1:-1)*(.87-Math.abs(side))*clamp((2.8-distance)/1.6,0,1):0
   o.offset=(o.offset||0)+(target-(o.offset||0))*(1-Math.exp(-dt*7))
   if(Math.abs(o.offset)>.02&&visible(x,y,x+o.offset*leg.dy,y-o.offset*leg.dx)){
    x+=o.offset*leg.dy;y-=o.offset*leg.dx
   }
   const yes=mode!=='plan'&&distance<115&&(!active||distance>(first?.68:.47))
   show(o,yes)
   if(!yes)continue
   if((orthographic&&mode==='all')||distance>65){
    const z=ground(x,y)
    o.root.position.set(x-196,250-y,z);o.root.rotation.z=o.angle=atan2(-leg.dx,-leg.dy)
    o.shadow.visible=false
   }else pose(o,x,y,atan2(-leg.dx,-leg.dy),v,dt,now)
  }
 }
 function tick(time){
  requestAnimationFrame(tick)
  const dt=Math.min(.12,(time-last)*.001)
  if(document.hidden||dt<(active||['entry','hall','pitch','dining'].includes(mode)?1/60:1/12)-.001)return
  last=time
  if(game?.frozen)return
  if(!paused)now+=dt
  if(!paused)updatePeople(dt)
  if(active)update(dt)
  if(active||(!paused&&mode!=='plan'))render()
 }
 function steer(dx,dy){
  if(game?.locked)return
  yaw-=dx*.005;tilt=clamp(tilt+dy*.004,-.33,.8)
 }
 function toggleMap(){mapOpen($('#mapPanel').hidden)}
 $('#perspective').onclick=()=>setFirst(!first)
 $('#leave').onclick=stop;$('#run').onclick=toggleRun
 $('#openMap').onclick=toggleMap;$('#closeMap').onclick=toggleMap
 $('#notice').onclick=()=>{cancel();statusUntil=0}
 $('#traffic').onclick=()=>{
  paused=!paused
  $('#traffic').textContent=paused?'继续人流':'暂停人流'
 }
 map.onclick=e=>{
  const r=map.getBoundingClientRect()
  const dest=free(400*(e.clientX-r.left)/r.width,500*(e.clientY-r.top)/r.height)
  mapOpen(false);go(dest)
 }
 for(const button of document.querySelectorAll('[data-arrive]'))button.onclick=()=>start(button.dataset.arrive)
 const arrows=['KeyW','KeyA','KeyS','KeyD','ArrowUp','ArrowDown','ArrowLeft','ArrowRight']
 addEventListener('keydown',e=>{
  if(e.ctrlKey||e.altKey||e.metaKey||e.target.tagName==='SELECT')return
  if(!active&&!e.repeat&&arrows.includes(e.code))$('#walk').click()
  if(!active)return
  if(game?.key(e))return
  if(arrows.includes(e.code))e.preventDefault()
  if(e.repeat)return
  if(e.code==='Escape'){
   if(!$('#mapPanel').hidden)mapOpen(false)
   else if(steps.length)cancel()
   else stop()
  }else if(e.code==='KeyV')setFirst(!first)
  else if(e.code==='KeyM')toggleMap()
  else if(e.code==='Space'){e.preventDefault();cancel()}
  else keys.add(e.code)
 })
 addEventListener('keyup',e=>keys.delete(e.code))
 addEventListener('blur',()=>{keys.clear();release()})
 function stickMove(e){
  if(pad.id!==e.pointerId)return
  const r=stick.getBoundingClientRect()
  const x=e.clientX-r.left-r.width*.5,y=e.clientY-r.top-r.height*.5
  const d=Math.max(r.width*.33,hypot(x,y))
  pad.x=x/d;pad.y=y/d;knob.style.transform='translate('+pad.x*33+'px,'+pad.y*33+'px)'
 }
 stick.onpointerdown=e=>{if(pad.id!==null)return;pad.id=e.pointerId;stick.setPointerCapture(e.pointerId);stickMove(e)}
 stick.onpointermove=stickMove
 stick.onpointerup=stick.onpointercancel=stick.onlostpointercapture=e=>{if(e.pointerId===pad.id)release()}
 /*GAME_EXTENSION*/
 requestAnimationFrame(tick)
 return {
  start,stop,tap,steer,get active(){return active},
  setMode(k){if(active)return;mode=k;updatePeople(0)},
  zoom(f){zoom=clamp(zoom*f,2.2,7.8)},
  state(){return {game:game?.state(),active,first,x:here[0],y:here[1],speed,remaining:steps.length,students:crowd.length,paused,now,yaw,visible:player.root.visible,clear:clear(...here)}}
 }
}
