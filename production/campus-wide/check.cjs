const {chromium}=require('playwright-core'),path=require('path'),url=require('url'),assert=require('assert')
;(async()=>{
 const b=await chromium.launch({headless:true,args:['--enable-gpu','--enable-unsafe-swiftshader'],...(process.env.TEST_PROXY?{proxy:{server:process.env.TEST_PROXY}}:{})})
 try{
 const p=await b.newPage({viewport:{width:1080,height:720}})
 const errors=[]
 p.on('pageerror',e=>errors.push(e.message));p.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,130))})
 await p.goto(process.argv[2]||url.pathToFileURL(path.resolve(__dirname,'../../campus/index.html')).href,{timeout:80000})
 await p.waitForFunction(()=>document.querySelector('#info')?.textContent.includes('校对'),null,{timeout:26000})
 assert.equal(await p.locator('option').count(),43)
 async function snapshot(k){if(process.env.SHOTS)await p.screenshot({path:path.join(process.env.SHOTS,k+'.jpg'),quality:91})}
 for(const k of ['all','entry','dining','hall','pitch','plan']){
   await p.click('#'+k);await snapshot(k)
 }
 await p.click('#tag');await p.selectOption('select','S04')
 assert((await p.locator('#info').innerText()).includes('62'))
 await p.click('#focus');await p.click('#south');await p.click('#north')
 await p.setViewportSize({width:390,height:844});await p.click('#plan');await snapshot('small')
 await p.click('#entry');await snapshot('smallGate')
 await p.click('#places a')
 await p.waitForFunction(()=>window.inspectCampus!==undefined,null,{timeout:40000})
 await p.click('#campus');await p.waitForSelector('body > canvas',{timeout:40000})
 console.log('layout, presets and round trip OK',errors)
 assert.deepEqual(errors,[])
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
