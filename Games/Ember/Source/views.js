import {T,cam,P,root,clamp,TAU,mix,mod,V} from './engine'
import {smooth} from './mechanism'
import * as R from './logic.mjs'
import {cellxy,CUBE,AZ,DX} from './layout'
const Q=Math.PI/2,M=Math.PI
export const aspect=()=>innerWidth/innerHeight,focusFor=R.focus
export const eye={a:R.art.eye[0],h:R.art.eye[1]}
// Frame a point given in the cabinet's own coordinates.
function frame(a,h,[bx,by,bz],v,w,shift=0,rise=0){
 const ratio=aspect(),x=-by,c=Math.cos(a),s=Math.sin(a)
 return {a,h,x:bx*c-x*s,y:bz,z:bx*s+x*c,size:Math.max(v,w/ratio),shift,rise}
}
export function shot(name,s,angle){
 const upright=aspect()<1.18,open=s.lid
 switch(name){
 case 'title':return upright?frame(-.24,.2,[0,0,4.2],26,14.5,0,-.26):frame(-.26,.19,[0,0,4.6],15.8,24,.4,-.02)
 case 'front':return frame(0,.06,[1.15,-3.2,2.95],4.5,8.1)
 case 'town':return frame(0,.06,[-.55,-3.2,2.6],3.8,4.4)
 case 'theatre':return frame(-.72,.33,[-3.55,-1.95,2.35],3.9,5.4)
 case 'east':return frame(Q,.08,[4.95,0,2.9],4.3,6.6)
 case 'rear':return frame(M,.08,[0,3.2,2.95],4.4,10.4)
 case 'lock':return frame(M,.1,[0,3.2,2.75],2.7,4.6)
 case 'top':return frame(-.22,.95,[0,-.3,5.6],6.8,11.8)
 case 'field':return frame(-.38,.6,[0,0,6.7],7.2,12.5)
 case 'vantage':return frame(eye.a,eye.h,[.2,.3,7.05],7.24,7.24)
 case 'lamp':return frame(-.3,.25,[-3,1.6,7.3],4.2,6)
 case 'spring':return frame(-.3,.42,[0,0,5.4],15,22)
 case 'glow':return frame(.5,.75,[-2.6,1.2,6.6],7,11)
 case 'free':default:{
  let a=angle??-.215
  return frame(a,open?.5:.24,[0,0,open?5.2:4.3],open?17:15.5,open?24:22.5)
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
 f.x*=1-space;f.z*=1-space;f.y=mix(f.y,4.6,space)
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
// Which close view a click on the cabinet asks for
export function identify(s,x,y){
 cast(x,y)
 let hits=ray.intersectObject(P.case,true)
 for(let h of hits){
  let names=[],hidden=false
  for(let o=h.object.parent;o&&o!==root;o=o.parent){names.push(o.name);if(!o.visible)hidden=true}
  if(hidden)continue
  let has=k=>names.includes(k)
  if(has('lantern'))return s.lamp===0?(s.lid?'lamp':'top'):'theatre'
  if(has('field'))return 'field'
  if(has('leafL')||has('leafR'))return 'top'
  if(has('north'))return 'front'
  if(has('east'))return 'east'
  if(has('rear'))return s.lid?'lock':'rear'
  if(has('west'))return 'theatre'
  let p=P.case.worldToLocal(h.point.clone())
  if(p.z>5.0)return s.lid?'field':'top'
  if(p.x<-2.45&&p.y<-.65)return 'theatre'
  if(p.y<-2.9)return 'front'
  if(p.x>4.7)return 'east'
  if(p.y>2.9)return s.lid?'lock':'rear'
  if(p.x<-4.7)return 'theatre'
 }
}
export function targets(s,f){
 let list=[]
 const dot=(k,i,o,z,r,ry=r,x=0,y=0,rect=false)=>list.push({k,i,o,z,x,y,r,ry,rect,n:1})
 if(s.final)return list
 const theatre=f==='theatre'||f==='free'
 if(f==='front'||f==='town'){
  if(R.walking(s)){
   for(let l=0;l<4;l++)dot('go',l,'btn'+l,.19,.14)
   dot('pawn',0,'man',.12,.2)
  }
  if(R.walking(s)&&s.tape.length)dot('rewind',0,'rewind',.1,.24)
  if(s.shutter&&!s.played)dot('play',0,'lever',.1,.22,.4,0,.25,true)
 }
 if(s.lit&&(f==='theatre'||f==='lamp'||f==='top'||f==='field')){
  for(let i of [1,2])if(f==='theatre'&&s.lamp!==i)dot('hang',i,'hook'+i,-.6,.4,.4,0,0,true)
  if(s.lamp!==0&&f!=='theatre')dot('hang',0,'hook0',-.6,.45,.45,0,0,true)
 }
 if(f==='theatre'&&s.lit&&!R.shadowed(s))for(let i=0;i<16;i++)dot('stack',i,'cell'+i,CUBE*s.stacks[i]+.012,.22,.22,0,0,true)
 if(f==='east'){
  if(R.shadowed(s)&&!s.doors)dot('unlatch',0,'latch',.1,.28)
  if(s.doors&&!R.counted(s))for(let i=0;i<7;i++)dot('drum',i,'east',.7,.27,.3,DX(i),-.85,true)
 }
 if(f==='top'&&R.counted(s)&&!s.lid)for(let o of ['leafL','leafR'])dot('lid',0,o,.4,2.4,2.95,o==='leafL'?2.37:-2.37,0,true)
 if((f==='lock'||f==='rear')&&s.lid&&!s.shutter)for(let i=0;i<3;i++)dot('dial',i,'rear',1.33,.29,.42,(i-1)*.66,-.2,true)
 return list
}
export function hit(s,f,x,y){
 let best,metric=2
 for(let a of targets(s,f)){
  let p=coord(a.o,x,y,a.z)
  let dx=(p.x-a.x)/a.r,dy=(p.y-a.y)/a.ry
  let score=a.rect?Math.max(Math.abs(dx),Math.abs(dy)):Math.hypot(dx,dy)
  if(score<=1&&score<metric){best=a.k==='dial'&&p.y<a.y-.15?{...a,n:-1}:a;metric=score}
 }
 return best
}
