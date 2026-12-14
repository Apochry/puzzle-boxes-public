import {T,cam,P,root,clamp,TAU,mix,mod,V} from './engine'
import {smooth} from './mechanism'
import * as R from './logic.mjs'
const Q=Math.PI/2,M=Math.PI
export const aspect=()=>innerWidth/innerHeight,focusFor=R.focus
export function shot(name,s,angle){
 const ratio=aspect(),upright=ratio<1.18,wide=s.wings.some(Boolean)
 function frame(a,h,y,z,v,w,x=0,shift=0,rise=0){
  return {a,h,y,z,size:Math.max(v,w/ratio),x,shift,rise}
 }
 switch(name){
 case 'title':return upright?frame(-.191,.193,6.167,0,28.28,14.8,0,0,-.235):frame(-.216,.181,6.163,0,16.92,24.27,0,.397,-.02)
 case 'front':return frame(0,.053,3.01,3.95,6.16,10.51)
 case 'desk':return frame(0,.814,2.32,4.73,7.18,11.4)
 case 'west':case 'east':return frame(name==='west'?-Q:Q,.21,2.89,4.48,5.96,7.19)
 case 'westDesk':case 'eastDesk':return frame(name==='westDesk'?-Q:Q,1.31,1.08,7.32,5.55,6.76)
 case 'rear':return frame(M,.081,3.03,3.43,6.19,10.1)
 case 'hart':return frame(0,.102,9.673,.5-7.229*s.roof,8.486,10.88)
 
 case 'rail':return frame(0,1.52,5.14,0,6.16,9.48)
 case 'lace':return frame(0,1.552,4.316,0,6.15,9.4)
 case 'herb':return frame(0,1.531,6.017,5.94,6.53,9.6)
 case 'garden':return frame(0,1.46,5.79,0,6.08,9.14)
 case 'thaw':return frame(-.222,.179,9.779,-6.723,8.59,12.1,-1.67)
 case 'spring':return frame(-.116,.462,7.116,-3.369,17.523,22.683,-.422)
 case 'petals':return frame(.284,.689,6.348,0,5.482,9.42)
 case 'free':default:{
  let a=angle??-.215,y=s.roof?1.36:0
  return frame(a,s.roof?.582:wide?.393:.193,s.roof?5.891:6.116,-y*Math.cos(a),s.roof?22.41:wide?19.881:16.823,wide?24.55:s.desk?16.91:14.43,y*Math.sin(a))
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
 f.x*=1-space;f.z*=1-space;f.y=mix(f.y,5.187,space)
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
  if(has('lid'))return 'hart'
  if(has('north'))return s.desk?'desk':'front'
  if(has('rear'))return 'rear'
  for(let i=0;i<2;i++){
   let name=i?'east':'west'
   if(has('wing'+(i?1:3))&&s.wings[i])return name+'Desk'
   if(has(name))return name
  }
  if(has('train')||has('track0')||has('track1'))return s.trays.every(Boolean)?s.lace?'garden':'lace':'rail'
  if(has('lace'))return s.lace?'herb':'lace'
  if(has('garden'))return 'garden'
  let p=P.case.worldToLocal(h.point.clone())
  if(p.z>5.05)return s.roof?s.trays.every(Boolean)?s.lace?'garden':'lace':'rail':'hart'
  if(Math.abs(p.x)>Math.abs(p.y)*1.38)return p.x<0?'west':'east'
  return p.y>0?'rear':s.desk?'desk':'front'
 }
}
export function targets(s,f){
 let list=[]
 const dot=(k,i,o,z,r,ry=r,x=0,y=0,rect=false,inner=0)=>list.push({k,i,o,z,x,y,r,ry,rect,inner,n:1})
 const key=(k,i,o,z,r,ry)=>dot(k,i,o+i,z,r,ry)
 const pad=(k,i,o,z,r,ry)=>dot(k,i,o,z,r,ry,0,0,true)
 if(s.final)return list
 if(f==='front'&&!s.desk){
  if(!R.noon(s)||s.harvest)for(let i=0;i<3;i++)dot('dial',i,'dial'+i,.122,[.861,1.301,1.826][i],undefined,0,0,false,[.407,.861,1.301][i])
  if(R.noon(s)&&!s.harvest)for(let i=0;i<2;i++)if(!s.latch[i])key('clasp',i,'clasp',.169,.361)
  dot('boss',0,'boss',.223,.407)
 }
 if(f==='desk'&&s.port<2)for(let j=0;j<2;j++){
  let key=j?'echo':'go'
  for(let i=0;i<4;i++)dot('go',j?mod(-i,4):i,key+i,.113,.303)
  dot('home',0,key+'home',.12,.232)
  dot('pawn',j,'pawn'+j,.331,.304)
 }
 for(let j=0;j<2;j++){
  let name=j?'east':'west'
  if(f===name+'Desk'&&!s.plates.includes(j)&&!s.hand.includes(j))dot('plate',j,'plate'+j,.065,1.71)
  if(f!==name)continue
  if(!s.wings[j])dot('wing',j,j?'knob1':'knob3',.213,.666,.366)
  else if(!j&&!R.grown(s))for(let i=0;i<16;i++)pad('tree',i,'grove'+i,.083,.378,.343)
  else if(j&&!R.landed(s)){
   for(let i=0;i<4;i++)key('wind',i,'wind',.123,.323)
   dot('resetIce',0,'thaw',.106,.249)
   dot('skate',0,'east',.258,1.929,1.631,-.475,0,true)
  }
 }
 if(f==='rear'&&s.hand.length)dot('dock',s.hand[0],'rear',.322,1.838)
 if(f==='rear'&&s.plates.length===2){
  if(s.phrase!==5){
   for(let i=0;i<2;i++)key('lever',i,'lever',.138,.946)
   for(let i of R.apertures(s))pad('pin',i,'pin'+i,.287,.206,.206)
  }else for(let i=0;i<2;i++)if(!s.bolt[i])dot('bolt',i,'block'+i,.233,.283,.583,0,0,true)
 }
 if(f==='hart'&&!s.roof){
  for(let i=0;i<5;i++)key('ring',i,'chimeTag',.068,.329,.404)
  if(s.song===10)dot('lift',0,'beat4',0,2.472,.537,.165,0,true)
 }
 if(f==='rail'&&s.roof){
  if(!s.run){
   for(let i of R.art.points)key('point',i,'switch',.062,.516)
   dot('train',0,'start0',.112,.378)
   dot('train',0,'train',.151,.365)
   dot('redo',0,'start1',.112,.372)
  }else for(let i=0;i<2;i++)if(!s.trays[i])pad('pull',i,'pull'+i,.103,.327,.51)
 }
 if(f==='lace'&&!s.lace){
  if(!R.loop(s.thread)){
   for(let i=0;i<40;i++)key('sew',i,'peg',.139,.337)
   pad('unwind',0,'shuttle',.101,.732,.206)
  }else pad('slide',0,'shuttle',.101,.771,.232)
 }
 if(f==='herb'&&s.lace&&!R.spring(s))for(let i of R.seeds.flat())key('press',i,'face',.079,.409)
 if(f==='garden'&&s.lace&&!s.harvest){
  if(R.spring(s))dot('raise',0,'release',.144,.532)
  else for(let i=0;i<3;i++)key('drive',i,'drive',.167,.371)
 }
 if((f==='free'||f==='rear')&&s.hand.length)for(let i of s.hand)dot(f==='rear'?'dock':'inspect',i,'plate'+i,.062,1.642)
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

