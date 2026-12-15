// One glance from 41, a turn towards the boxes, then the original courtyard take.
const introLength=7.35,walkEnd=10
const ease=(t,a,b)=>T.MathUtils.smoothstep(t,a,b)
const framing=(fov,span)=>Math.max(fov,Math.min(96,360/pi*Math.atan(span/cam.aspect)))
function tourCamera(t,p){
 if(t<0){
  const s=t+introLength,pass=(a,b)=>ease(s,a,b)
  const glance=pass(.38,2.32), turn=pass(3.36,5.86), out=pass(4.38,7.35)
  const x=-14.28+.23*pass(.2,2.8)-.51*pass(3.15,4.52)+4.6*pass(4.37,8.35)
  const y=-.64-2.17*pass(.08,3.02)+1.22*pass(3.5,5.99)-1.08*pass(5.92,7.83)
  const sway=.012*Math.sin(9.55*s)*(.98-.85*pass(1.95,2.79)+.87*turn)
  p.set(x,y,1.677+sway-.107*pass(5.88,6.36))
  yaw=-2.257-.727*glance-.012*pass(1.5,3.4)-.67*pass(3.29,4.78)-.67*pass(4.76,5.95)+.188*pass(5.8,7.35)
  pitch=.244-.168*glance-.623*pass(3.41,4.78)+.37*pass(4.94,6.13)-1.103*pass(6.12,7.35)+sway*.29
  const open=framing(57,.44), far=framing(34,.187), exit=framing(62,.41)
  cam.fov=open+(far-open)*pass(.64,2.65)+(exit-far)*pass(3.29,4.99)+(55+(cam.aspect<1?14:0)-exit)*out
  return
 }
 const step=(a,b)=>ease(t,a,b)
 p.set(-1.8+.87*step(0,9),-16.5+t*.68,1.56+.021*Math.sin(10*t))
 pitch=-1.28+1.29*step(.64,2.2)-.1*step(6.8,8.1)+.15*step(8.1,10)+.007*Math.cos(5*t)
 yaw=-.36+.57*step(2.25,4.48)-.78*step(6.1,8.08)+.61*step(8.2,10)
 cam.fov=55+(cam.aspect<1?14:0)
}
