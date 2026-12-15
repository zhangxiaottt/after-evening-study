const {chromium}=require('playwright-core'),path=require('path'),url=require('url')
;(async()=>{
const browser=await chromium.launch({channel:'msedge',headless:true,args:['--enable-unsafe-swiftshader','--disable-background-timer-throttling']})
try{
const page=await browser.newPage({viewport:{width:1280,height:720}})
page.on('pageerror',e=>console.log(e.message));page.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,1800))})
await page.goto(url.pathToFileURL(path.resolve('refined.html')).href)
await page.waitForSelector('canvas',{timeout:8000});await page.waitForSelector('#load',{state:'detached',timeout:20000})
await page.evaluate(()=>{document.querySelector('#pause').click();document.querySelector('nav button').click()})
await page.waitForTimeout(550);await page.screenshot({path:'web.jpg',quality:94})
for(let i of [1,2,3,4]){
 await page.evaluate(i=>document.querySelectorAll('nav button')[i].click(),i)
 await page.waitForTimeout(450)
 await page.screenshot({path:'web'+i+'.jpg',quality:90})
 console.log(i,await page.locator('nav .active').innerText())
}
}finally{await browser.close()}
})().catch(e=>{console.log(e.message.slice(0,1000));process.exitCode=1})
