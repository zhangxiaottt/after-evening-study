const fs=require("fs"),{chromium}=require("playwright-core")
;(async()=>{
const original=fs.readFileSync('../../放学以后.html','utf8')
function piece(a,b){let l=original.indexOf(a),r=original.indexOf(b,l);if(l<0||r<0)throw Error(a);return original.slice(l,r)}
const source=piece('var uo=i=>document','function j0(')+piece('Pt("19_','Jh();or.traverse')
const js=source.replace(/function go\(.+?(?=function P\()/s,
 'function go(i,e,t,n,s,r,o,a,c=0,l=null,h=null,f=.94){'+
 'if(l===Qh)return; if(typeof c=="number")lo.setFromAxisAngle(Rt.DEFAULT_UP,c);else if(Array.isArray(c))lo.setFromEuler(z0.set(...c));else lo.copy(c);'+
 'items.push([xi.name,i===O0?0:i===B0?1:2,e,t,n,s,r,o,a,lo.toArray(),l?.name||null,h])}')
const browser=await chromium.launch({channel:'msedge',headless:true})
try{
const page=await browser.newPage()
await page.route('**/*',r=>r.abort())
await page.addScriptTag({path:'node_modules/three/build/three.min.js'})
const result=await page.evaluate(src=>{
const data=new Function('const {Vector3:U,MathUtils:Ts,Scene:fi,Group:Hn,BoxGeometry:Di,PlaneGeometry:ui,CylinderGeometry:Kr,IcosahedronGeometry:js,Matrix4:et,Matrix3:Pe,Quaternion:Zt,Euler:ln,Color:Le,Object3D:Rt,CanvasTexture:$r,SRGBColorSpace:Ft,RepeatWrapping:Pi}=THREE;const items=[];'+src+
';return {items,geometries:[O0,B0,$h].map(g=>[Array.from(g.attributes.position.array),Array.from(g.index.array),Array.from(g.attributes.uv.array)]),maps:[...zc].filter(([k])=>items.some(a=>a[10]===k)).map(([k,t])=>[k,t.image.toDataURL(t.image.width>460?"image/jpeg":"image/png",.94)])}')()
return data},js)
const textures={}
result.maps.forEach(([name,uri],i)=>{
 let id='friend'+String(i).padStart(2,'0'),ext=uri.includes('image/jpeg')?'jpg':'png'
 fs.writeFileSync(id+'.'+ext,Buffer.from(uri.split(',')[1],'base64'))
 textures[name]=[id,ext];console.log(id,name)
})
fs.writeFileSync('corridor.json',JSON.stringify({textures,items:result.items,geometries:result.geometries}))
console.log(result.items.length)
}finally{await browser.close()}
})().catch(e=>{console.log(String(e).slice(0,800));process.exitCode=1})
