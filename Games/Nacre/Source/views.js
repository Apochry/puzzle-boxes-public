import {T,cam,P,root,clamp,TAU,mix,mod,V} from './engine'
import {smooth,tile} from './mechanism'
import * as R from './logic.mjs'
const Q=Math.PI/2,M=Math.PI
export const aspect=()=>innerWidth/innerHeight
export function finder(a=-.346,h=.329){
 return {a,h,x:-1.297*Math.cos(a)-2.61*Math.sin(a),z:2.61*Math.cos(a)-1.297*Math.sin(a),y:6.684,size:Math.max(2.781,3.691/aspect()),shift:0,rise:0}
}
export function shot(name,s,angle){
 let a=aspect(),upright=a<1.10,opened=!!s.lid
 function frame(a,h,y,z,v,w,x=0,shift=0,rise=0){
  return {a,h,y,z,size:Math.max(v,w/aspect()),x,shift,rise}
 }
 switch(name){
 case 'sight':return finder()
 case 'title':return upright?frame(.335,.253,3.55,0,15.17,10.978,0,0,-.291):frame(.365,.268,3.61,0,11.31,16.88,0,.394,.019)
 case 'tide':return frame(0,.106,2.254,2.577,3.8,8.841)
 case 'tools':return frame(.003,.958,1.097,3.328,3.6,8.48)
 case 'rear':return frame(M,.099,2.165,2.777,3.84,8.796)
 case 'bolt':return frame(M,.046,2.146,2.526,3.682,5.936)
 case 'left':case 'right':return frame(name==='left'?-Q:Q,.094,2.228,4.141,4.594,6.027)
 case 'crane':case 'river':return frame(name==='crane'?-Q:Q,.034,1.873,4.197,2.781,3.163,name==='crane'?1.017:-1.017)
 case 'lid':return frame(.376,.579,4.273,0,12.87,13.757)
 case 'map':return frame(0,1.109,3.011,.089,4.895,8.77)
 case 'lower':return frame(0,1.33,2.573,0,4.983,8.779)
 case 'atlas':return frame(M,.098,opened?6.038:5.789,opened?6.695:1.645,4.27,4.877,.723)
 case 'singer':return frame(.09,.123,opened?5.945:5.628,opened?-4.86:.212,4.637,9.067,opened?.428:0)
 case 'chorus':return frame(.096,.402,5.681,-2.215,6.972,9.754,.279)
 case 'detail':return frame(-.196,.474,4.922,.562,2.215,3.652,.132)
 case 'end':return frame(.327,.477,3.588,-1.74,13.94,17.406,.65)
 case 'wide':return frame(.491,.655,3.975,-1.339,13.443,17.976,.838)
 case 'stand':return frame(.243,.25,4.533,.4,9.167,10.845)
 case 'free':default:{
  let u=angle??.379,w=R.spread(s),off=s.lid*1.984
  return frame(u,opened?.527:.288,opened?3.897:3.258,-off*Math.cos(u),w?13.23:opened?12.978:10.714,w?17.513:opened?14.567:11.108,off*Math.sin(u))
 }
 }
}
export const side=n=>n<0?'left':'right'
export const spin=(a,b)=>mod(b-a+M,TAU)-M
export function blend(from,to,t){
 let u=smooth(t),f={}
 for(let k in to)f[k]=mix(from[k]||0,to[k],u)
 f.a=from.a+spin(from.a,to.a)*u
 let d=Math.abs(spin(from.a,to.a)),away=Math.min(1,d/.852+Math.abs(to.h-from.h)*.521)
 let space=Math.sin(M*t)**2*away
 f.size+=space*Math.max(0,12-f.size)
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
  if(h.object.material.name==='azoth')continue
  for(let o=h.object.parent;o&&o!==root;o=o.parent){names.push(o.name);if(!o.visible)hidden=true}
  if(hidden)continue
  let has=n=>names.includes(n)
  if(has('platform')&&R.over(s))return 'detail'
  if(has('atlas'))return 'atlas'
  if(has('lid'))return R.stage(s)==='sight'?'sight':'singer'
  if(has('drawer'))return s.drawer?'tools':'tide'
  if(has('facade')||has('junk')&&s.harbor<0)return 'tide'
  if(has('rear'))return R.traced(s)&&!s.drive?'bolt':'rear'
  if(has('bed0')||has('bed1')||has('junk'))return 'map'
  if(has('lower')||has('lift'))return 'lower'
  for(let d of [-1,1]){
   if(has('end'+d)||names.some(n=>n.startsWith('link'+d)))return side(d)
  }
  let p=P.case.worldToLocal(h.point.clone())
  if(s.lid===1&&Math.abs(p.x)<3.99&&p.z>3.474)return R.spread(s)?'lower':'map'
  return Math.abs(p.x)>3.55?side(p.x):p.y>0?(R.traced(s)&&!s.drive?'bolt':'rear'):'tide'
 }
 return null
}
export function targets(s,f){
 let list=[]
 function dot(name,i,o,x,y,z,r,ry=r){
  list.push({name,i,o,x,y,z,r,ry})
 }
 if(f==='tide'||f==='tools'){
  if(s.drawer&&f==='tools'){
   if(!s.loupe)dot('get',0,'drawer',-1.398,.884,.32,1.197,.691)
   if(!s.key)dot('get',1,'drawer',1.243,.877,.432,1.198,.57)
  }
  dot('pull',0,'pull',0,0,.232,1.371,.298)
  if(f==='tide'){
   if(!s.boat)dot('sail',s.ship,'facade',(s.ship-3.5)*.814,-.011+s.tide[s.ship]*.195,.41,.419,.348)
   if(!R.dock(s))for(let i=1;i<7;i++)dot('bar',i,'bar'+i,0,-.205,.354,.391,.373)
  }
 }
 if(f==='rear'&&!R.traced(s))for(let j=0;j<2;j++)for(let i=0;i<10;i++)dot('dot',j*10+i,'dot'+j+'_'+i,0,0,.037,.175)
 if(f==='bolt'&&!R.escaped(s))R.pieces.forEach(([v,r,n],i)=>dot('block',i,'block'+i,0,0,.123,n*.233,.239))
 if(f==='left'||f==='right'||f==='crane'||f==='river'){
  let d=f==='left'||f==='crane'?-1:1,side='end'+d
  if(f==='left'||f==='right'){
   if(s.drive===d)dot('handle',d,'winder',0,1.216,.17,.36)
   dot('drive',d,'drive'+d,0,0,.148,.34)
   if(!s.released[d===-1?0:1])dot('pin',d,'latch'+d,0,0,.139,.281)
  }
  if(d===1&&!R.crossed(s)){
   dot('undo',0,'river',0,-.166,.139,.182)
   for(let i=0;i<6;i++)dot('fish',i,'swim'+i,0,0,.084,.166)
  }
  if(d===-1&&!R.painted(s))for(let i=0;i<3;i++)dot('ring',i,'feather'+i,0,0,.061,[.309,.636,.972][i])
 }
 if(f==='map'&&!R.spread(s)){
  if(!R.moored(s))for(let i=0;i<8;i++)dot('isle',i,'isle'+i,0,0,.091,.862)
  else for(let j=0;j<2;j++)if(!s.bails[j])dot('bail',j,'bail'+j,.15*(2*j-1),0,.063,.296)
 }
 if(f==='lower'&&R.spread(s)){
  if(!R.guided(s))for(let j=0;j<4;j++)dot('star',j,'star'+j,0,0,.061,.747)
  if(!s.shutter)dot('reed',0,'lower',0,-.562,2.52,1.91,1.20)
  dot('crescent',0,'lower',0,1.16,2.665,1.429,.579)
  if(s.shutter&&!R.over(s))dot('lift',0,'lift',0,0,.463+2.846*s.jack,1.765,.987)
 }
 if(f==='atlas')dot('return',0,'atlas',0,0,.063,1.561)
 return list
}
export function hit(s,f,x,y){
 for(let a of targets(s,f)){
  let p=coord(a.o,x,y,a.z)
  let dx=(p.x-a.x)/a.r,dy=(p.y-a.y)/a.ry
  let inside=['bar','reed','block','pull','get','sail','lift'].includes(a.name)?Math.max(Math.abs(dx),Math.abs(dy))<=1:dx*dx+dy*dy<=1
  if(inside)return a
 }
}

