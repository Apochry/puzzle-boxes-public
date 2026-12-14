import {T,cam,P,root,clamp,TAU,mix,mod,V} from './engine'
import {smooth,dieXY} from './mechanism'
import * as R from './logic.mjs'
const Q=Math.PI/2,M=Math.PI
export const aspect=()=>innerWidth/innerHeight
export function shot(name,s,angle){
 const ratio=aspect(),upright=ratio<1.18,wide=s.pull.some(Boolean)
 function frame(a,h,y,z,v,w,x=0,shift=0,rise=0){
  return {a,h,y,z,size:Math.max(v,w/ratio),x,shift,rise}
 }
 switch(name){
 case 'title':return upright?frame(-.187,.193,5.009,0,21.64,13.19,0,0,-.24):frame(-.268,.179,4.41,0,14.654,24.091,0,.392,-.023)
 case 'front':return frame(0,.101,2.622,3.159,4.33,8.149)
 case 'drawer':return frame(0,1.184,1.361,4.254,3.74,7.159)
 case 'westTop':case 'eastTop':return frame(0,1.451,4.751,0,2.718,3.36,(name==='westTop'?-1:1)*(4.61+3.24*s.pull[+(name==='eastTop')]))
 case 'west':case 'east':return frame(name==='west'?-Q:Q,.06,2.634,5.8,4.307,6.992)
 case 'loom':return frame(M,.061,2.634,3.623,4.37,8.65)
 case 'city':return frame(M,.812,2.106,4.436,5.98,8.88)
 case 'handles':return frame(0,.151,2.811,3.22,6.79,wide?18.3:13.09)
 case 'oblique':return frame(.302,1.084,2.995,-1.541,5.445,5.153,-4.947)
 case 'dice':case 'mirrors':return frame(0,1.351,2.989,0,5.687,4.483,(name==='dice'?-1:1)*5.181)
 case 'score':return frame(M,.083,6.9,1.072+s.lid*5.539,4.588,5.133)
 case 'bird':return frame(0,.183,7.224,-5.539*s.lid+.33,5.98,10.03)
 case 'bells':return frame(0,.189,5.831,-5.539*s.lid+1.772,3.206,5.441)
 case 'roof':return frame(.158,.381,3.729,-1.791,15.17,22.362,.36)
 case 'lock':return frame(0,1.411,4.13,0,5.689,7.886)
 case 'planets':return frame(0,1.381,3.747,0,5.671,7.977)
 case 'light':return frame(.061,.566,5.107,-1.749,7.919,9.514,.13)
 case 'final':return frame(.247,.366,3.582,-1.894,15.229,22.527,.752)
 case 'wide':return frame(-.387,.538,3.819,-1.789,16.806,24.028,-.719)
 case 'portrait':return frame(-.411,.169,7.403,-5.04,6.187,10.135,-2.62)
 case 'solo':return frame(.154,.074,7.157,-4.521,6.728,10.81,.757)
 case 'free':default:{
  let a=angle??-.199,y=s.lid?2.13:0
  return frame(a,s.lid?.437:wide?.397:.202,wide?3.933:4.32,-y*Math.cos(a),s.lid?16.17:wide?13.861:12.748,wide?23.64:14.122,y*Math.sin(a))
 }
 }
}
export const spin=(a,b)=>mod(b-a+M,TAU)-M
export function blend(from,to,t){
 let u=smooth(t),f={}
 for(let k in to)f[k]=mix(from[k]||0,to[k],u)
 f.a=from.a+spin(from.a,to.a)*u
 let d=Math.abs(spin(from.a,to.a)),away=Math.min(1,d/.852+Math.abs(to.h-from.h)*.521)
 let space=Math.sin(M*t)**2*away
 f.size+=space*Math.max(0,16-f.size)
 f.x*=1-space;f.z*=1-space;f.y=mix(f.y,3.648,space)
 return f
}
const ray=new T.Raycaster(),vec=new T.Vector2()
function cast(x,y){vec.set(x*2/innerWidth-1,1-y*2/innerHeight);ray.setFromCamera(vec,cam)}
export function coord(o,x,y,z=0){
 cast(x,y)
 if(typeof o==='string')o=P[o]
 const loc=o.worldToLocal(ray.ray.origin.clone()),dir=ray.ray.direction.clone().transformDirection(o.matrixWorld.clone().invert())
 if(Math.abs(dir.z)<.001)return new V(99,99,99)
 return loc.addScaledVector(dir,(z-loc.z)/dir.z)
}
export function project(part,x=0,y=0,z=0){
 let pt=P[part].localToWorld(new V(x,y,z)).project(cam)
 return [(1+pt.x)*.5*innerWidth,(1-pt.y)*.5*innerHeight]
}

export function identify(s,x,y){
 cast(x,y)
 let hits=ray.intersectObject(P.case,true)
 for(let h of hits){
  let names=[],hidden=false
  for(let o=h.object.parent;o&&o!==root;o=o.parent){names.push(o.name);if(!o.visible)hidden=true}
  if(hidden)continue
  let has=k=>names.includes(k)
  if(has('score'))return 'score'
  if(has('bells')||has('pendant'))return 'bells'
  if(has('lid'))return 'bird'
  if(has('stage'))return s.folio?'city':'loom'
  if(has('front'))return 'front'
  if(has('orrery'))return s.rise?'light':'planets'
  for(let i=0;i<2;i++){
   let d=R.side(i)
   if(has('door'+d))return s.doors?s.rise?'light':'planets':'lock'
   if(has('tray'+d))return i?'mirrors':'dice'
   if(has('key'+d))return s.docked[i]?(i?'eastTop':'westTop'):'drawer'
   if(has('tower'+d)){
    if(has('wind'+d))return 'handles'
    if(has('bay'+d))return s.folio?'city':'loom'
    if(s.pull[i])return s.lid?'roof':'handles'
    if(has('socket'+d))return i?'eastTop':'westTop'
    return i?'east':'west'
   }
  }
  if(has('drawer'))return s.drawer?'drawer':'front'
  let p=P.case.worldToLocal(h.point.clone())
  if(p.z>3.659&&s.lid)return !s.doors?'lock':s.rise?'light':'planets'
  return p.y>0?'loom':'front'
 }
}
export const focusFor=(s,st=R.stage(s))=>({
 pull:'front',balance:'west',spectrum:'east',pawl:'loom',folio:'loom',extend:'handles',finial:'roof',doors:'lock',orbits:'planets',rise:'planets',dawn:'light',pendant:'bells',end:'final'
})[st]||st
export function targets(s,f){
 let list=[]
 function dot(name,i,o,x,y,z,r,ry=r,n=1,rect=false){list.push({name,i,o,x,y,z,r,ry,n,rect})}
 function ring(name,i,o,r,t){dot(name,i,o,0,0,.11,r,r);list.at(-1).inner=r-t}
 if(s.final)return list
 const facing=f!=='free'||P.front.worldToLocal(cam.position.clone()).z>0
 if(f==='front'&&!R.home(s)){
  for(let i=0;i<4;i++)dot('move',i,'windrose'+i,0,.012,.088,.221,.151)
  dot('zero',0,'rewind',0,0,.084,.165)
 }
 if((f==='front'||f==='free'&&facing)&&R.home(s)&&!s.drawer)dot('drawer',0,'pull',0,0,.391,1.402,.313,1,true)
 if(f==='drawer'&&s.drawer)for(let i=0;i<2;i++)if(!s.docked[i])dot('key',i,'key'+R.side(i),0,0,.099,.766)
 for(let i=0;i<2;i++){
  let d=R.side(i),q=i?'eastTop':'westTop'
  if(f===q&&s.docked[i]&&!s.opened[i]){
   for(let j=0;j<3;j++)ring('ward',i*3+j,'key'+d,.682-j*.177,.177)
  }
 }
 if(f==='west'&&s.opened[0]&&!R.balanced(s)){
  for(let i=0;i<5;i++)dot('mass',i,'mass'+i,0,.001,.114,.222,.178,1,true)
  for(let i=0;i<5;i++)dot('hook',i,'hook'+i,0,-.024,.224,.216,.186)
 }
 if(f==='east'&&s.opened[1]&&s.glass<2){
  for(let i=0;i<3;i++){
   dot('mask',i,'lightbox',-2.036,.793*(1-i),.21,.357)
   dot('flip',i,'flip'+i,0,0,.097,.219)
  }
 }
 if(f==='city'&&s.folio&&!R.shaded(s))for(let i=0;i<5;i++)for(let n of [-1,1])dot('cast',i,'cast'+i+'_'+n,0,0,i===4?.024:.125,i===4?.214:.32,i===4?.198:.265,n,true)
 if(f==='loom'&&!s.folio){
  if(R.woven(s))dot('folio',0,'fob',0,0,.19,.447,.212)
  for(let i=0;i<2;i++)if(!s.pawl[i]&&(i?s.glass===2:R.balanced(s)))dot('pawl',i,'pawl'+i,0,0,.102,.255)
  if(s.pawl.every(Boolean)&&!R.woven(s))for(let i=0;i<28;i++)dot('pin',i,'pin'+i,0,0,.193,.258)
 }
 if(facing&&['handles','free','front'].includes(f)&&R.shaded(s))for(let i=0;i<2;i++)if(!s.pull[i])dot('handle',i,'wind'+R.side(i),0,-.231,.422,.557,.709)
 if((f==='dice'||f==='oblique')&&s.pull[0]&&!R.landed(s)){
  dot('cube',0,'paving',...dieXY(s.die[0]),.518,.282,.282,1,true)
  for(let i=0;i<30;i++)if(i!==s.die[0])dot('roll',i,'flag'+i,0,0,.094,.276,.276,1,true)
 }
 if(f==='mirrors'&&s.pull[1]&&!R.lit(s)){
  for(let i=0;i<12;i++)dot('reflector',i,'reflector'+i,0,0,.17,.279)
 }
 if(f==='score'&&R.landed(s)&&R.lit(s)){
  if(!s.canon)for(let i=1;i<3;i++)ring('drum',i,'drum'+i,1.273-i*.271,.271)
  dot('play',0,'play',0,0,.222,.474)
 }
 if(facing&&['bells','bird','free'].includes(f)&&!s.lid){
  if(s.canon)for(let i=0;i<5;i++)dot('note',i,'tune'+i,0,0,.03,.29,.35)
  if(s.music.length===6)dot('pendant',0,'pendant',0,0,.167,.313)
 }
 if(s.lid&&!s.doors&&['roof','free','handles','westTop','eastTop'].includes(f))for(let i=0;i<2;i++){
  if(!s.fin[i])dot('fin',i,'tower'+R.side(i),0,-1.909,6.315,.431,.52)
 }
 if(f==='lock'&&s.fin.every(Boolean)&&!s.doors){
  if(R.clear(s.cams)){
   for(let i=0;i<2;i++)dot('split',i,'keeper'+R.side(i),0,0,.09,2.56,2.311,1,true)
  }else{
   for(let i=0;i<2;i++)for(let n of [-1,1])dot('slide',i,'keeper'+R.side(i),0,n*1.931,.06,.263,.219,n)
   for(let i=0;i<5;i++){
    let d=i%2?1:-1
    dot('slide',i+2,'slider'+i,d*1.584,0,.143,.441,.323,1,true)
    dot('slide',i+2,'slider'+i,d*.116,0,.103,1.12,.287,-1,true)
   }
   for(let i=0;i<2;i++)dot('rack',i,'keeper'+R.side(i),0,0,.115,.171,1.758,1,true)
  }
 }
 if((f==='planets'||f==='light')&&s.doors){
  if(!R.sorted(s)||s.rise){
   for(let i=0;i<2;i++)for(let n of [-1,1])dot(s.rise?'beam':'orbit',i,'sky'+R.side(i),.395*n,0,.164,.292,.581,-n,true)
   if(R.ready(s)&&s.rise)dot('dawn',0,'pendant',0,0,.206,.525)
  }else dot('sun',0,'orrery',0,0,.338,.377)
 }
 return list
}
export function hit(s,f,x,y){
 let best,metric=2
 for(let a of targets(s,f)){
  let p=coord(a.o,x,y,a.z)
  let dx=(p.x-a.x)/a.r,dy=(p.y-a.y)/a.ry
  let score=a.rect?Math.max(Math.abs(dx),Math.abs(dy)):Math.hypot(dx,dy)
  if(score<=1&&(!a.inner||score*a.r>a.inner)&&score<metric){best=a;metric=score}
 }
 return best
}

