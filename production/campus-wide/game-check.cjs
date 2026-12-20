const {chromium}=require('playwright-core'),path=require('path'),url=require('url'),assert=require('node:assert/strict')
;(async()=>{
 const b=await chromium.launch({headless:true,args:['--enable-gpu','--enable-unsafe-swiftshader']})
 try{
 const p=await b.newPage({viewport:{width:1280,height:760}})
 const errors=[]
 p.on('pageerror',e=>{errors.push(e.message);console.log(e.message)})
 p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,320))})
 const state=()=>p.evaluate(()=>inspectWalk())
 async function shot(name){if(process.env.SHOTS)await p.screenshot({path:path.join(process.env.SHOTS,name+'.jpg'),quality:90})}
 const visit=async()=>{
  await p.goto(url.pathToFileURL(path.resolve(__dirname,'../../game/index.html')).href)
  await p.waitForFunction(()=>!!window.inspectWalk,null,{timeout:20000})
 }
 await visit();await shot('title')
 await p.click('#play');await p.waitForTimeout(450);await shot('game')
 await p.keyboard.press('p')
 await p.waitForSelector('#story img');await p.click('#choices button:first-child')
 const a=await state();console.log(a)
 await p.keyboard.press('b')
 await p.keyboard.down('w');await p.waitForFunction(x=>inspectWalk().x<x-.4,a.x);await p.keyboard.up('w')
 await shot('bike');assert((await state()).game.bike)
 await p.click('#mission')
 await p.waitForFunction(()=>inspectWalk().game.near==='friend')
 await p.keyboard.press('e');await shot('talk');await p.click('#choices button:first-child')
 assert.equal((await state()).game.stage,1)
 await p.keyboard.press('Escape')
 await p.waitForSelector('#overlay:not([hidden])');await p.keyboard.press('Escape')
 await visit();await p.click('#play')
 assert.equal((await state()).game.stage,1)
 await p.setViewportSize({width:390,height:844})
 await p.click('#cycle');await shot('phone')
 await p.click('#openMap');await shot('gameMap');await p.click('#closeMap')
 await p.click('#cycle')
 await p.click('#mission');await p.waitForFunction(()=>inspectWalk().game.near==='page')
 await p.click('#interact');assert.equal((await state()).game.pages,1)
 // Test-only simulation driver. The shipped page has no time skip or autopilot for races.
 const fs=require('fs')
 const code=fs.readFileSync(path.resolve(__dirname,'../../game/index.html'),'utf8')
 const testCode=code.replace('game=(()=>{',`
 window.follow=()=>{
  for(let i=0;i<2000&&steps.length;i++){
   now+=.09;move(.09);game.frame(.09)
  }
  update(0);render()
  if(steps.length)throw Error('Route timeout')
 }
 window.lapTest=()=>{
  let frames=0
  while(game.race&&frames++<2000){
   const [x,y]=game.state().goal
   const target=atan2(here[0]-x,here[1]-y)
   const steer=atan2(sin(yaw-target),cos(yaw-target))
   now+=.05;game.ride(.05,1,clamp(steer*5,-1,1),true);game.frame(.05)
  }
  if(game.race)throw Error('Missed gate '+JSON.stringify(game.state()))
 }
 game=(()=>{`)
 await p.route('**/game/index.html',r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:testCode}))
 await p.setViewportSize({width:1200,height:740})
 await visit();await p.click('#play')
 const navigate=async()=>{
  await p.click('#mission');await p.evaluate(()=>follow())
  const a=await state();console.log('Goal reached',a.game.goal)
  assert(a.clear);assert(a.game.near)
 }
 const use=async()=>p.keyboard.press('e')
 const ok=async()=>p.click('#choices button:first-child')
 for(let i=0;i<2;i++){await navigate();await use()}
 assert.equal((await state()).game.stage,2)
 await navigate();await shot('food');await use();await ok()
 assert.equal((await state()).game.stage,3)
 await navigate();await use();await shot('photo')
 assert.equal((await state()).game.stage,4)
 assert((await p.locator('#story img').getAttribute('src')).length>10000)
 await ok();await p.keyboard.press('v')
 for(let i=0;i<8;i++){await navigate();if(i===6)await shot('lamps');await use();await ok()}
 assert.equal((await state()).game.cards,8)
 await navigate();await use();await ok();await shot('race')
 await p.evaluate(()=>lapTest())
 assert((await state()).game.best>0);await shot('finish')
 await ok();await visit();await p.click('#play')
 assert((await state()).game.best>0);assert.equal((await state()).game.cards,8)
 await p.click('#menu');await p.getByText('重新开始',{exact:true}).click()
 await p.getByText('确认重开',{exact:true}).click();assert.equal((await state()).game.stage,0)

 assert.deepEqual(errors,[]);console.log('Game OK')
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
