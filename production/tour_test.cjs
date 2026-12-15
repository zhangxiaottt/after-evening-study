const {chromium}=require('playwright-core'),path=require('path'),url=require('url'),fs=require('fs')
;(async()=>{
const browser=await chromium.launch({channel:'msedge',headless:true,args:['--enable-unsafe-swiftshader','--disable-background-timer-throttling']})
try{
 const page=await browser.newPage({viewport:{width:1100,height:619}})
 const errors=[]
 page.on('pageerror',e=>errors.push(e.message));page.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,500))})
 const html=fs.readFileSync('refined.html','utf8')
 const probe=html.replace('draw(last);', 'window.sampleTour=t=>{choose(4);pause(true);time=t-introLength;dirty=true;draw(last);return [spot,cam.position.toArray(),yaw,pitch,cam.fov]};draw(last);').replace('requestAnimationFrame(draw)\n}', '/* manual time */\n}')
 await page.setContent(probe,{waitUntil:'load'})
 await page.waitForSelector('#load',{state:'detached',timeout:26000})
 const tests=process.argv.slice(2).map(Number)
 for(const t of tests){
  if(t===99){await page.setViewportSize({width:390,height:844});continue}
  const info=await page.evaluate(t=>t<0?document.querySelector('nav button').click():window.sampleTour(t),t)
  console.log(t,info?.[0],await page.locator('nav .active').innerText())
  await page.screenshot({path:'look'+(page.viewportSize().width===390?'m':'')+t+'.jpg',quality:93})
 }
 console.log(errors)
}finally{await browser.close()}
})().catch(e=>{console.log(e.message.slice(0,1000));process.exitCode=1})
