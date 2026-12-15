const fs=require('fs'),{chromium}=require('playwright-core')
;(async()=>{
 const dir='frames41'
 fs.mkdirSync(dir,{recursive:true})
 const browser=await chromium.launch({channel:'msedge',headless:true,args:['--enable-gpu','--enable-unsafe-swiftshader','--disable-background-timer-throttling']})
 try{
  const page=await browser.newPage({viewport:{width:1280,height:720}})
  page.on('pageerror',e=>console.log(e.message))
  const html=fs.readFileSync('refined.html','utf8')
  const probe=html.replace(/const ratio=Math\.min\([^\n]*/,'const ratio=1.5').replace('draw(last);', 'window.getFilmFrame=t=>{choose(4);pause(true);time=t-introLength;dirty=true;draw(last);ctx.fillStyle="#0a1220";ctx.fillRect(0,0,1920,1080);ctx.globalAlpha=Number(c.style.opacity||1);ctx.drawImage(c,0,0);ctx.globalAlpha=1;return target.toDataURL("image/jpeg",.963).split(",")[1]};const target=document.createElement("canvas");target.width=1920;target.height=1080;const ctx=target.getContext("2d");draw(last);').replace('requestAnimationFrame(draw)\n}', '/* frame stepping */\n}')
  await page.setContent(probe,{waitUntil:'load'})
  await page.waitForSelector('#load',{state:'detached',timeout:30000})
  let start=Date.now()
  for(let k=0;k<417;k++){
   let p=dir+'/'+String(k+1).padStart(4,'0')+'.jpg'
   if(fs.existsSync(p))continue
   let d=await page.evaluate(t=>window.getFilmFrame(t),k/24)
   fs.writeFileSync(p,Buffer.from(d,'base64'))
   if(k%40===0)console.log(k,(Date.now()-start)/1000)
  }
 }finally{await browser.close()}
})().catch(e=>{console.log(String(e));process.exitCode=1})
