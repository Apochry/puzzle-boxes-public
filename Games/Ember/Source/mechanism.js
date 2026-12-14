import {T,P,clamp,mix,mod,TAU,lightPart,canvas} from './engine'
import * as R from './logic.mjs'
import {RX,RY,cellp,cellxy,tray,AX,AY,AZ,PITCH,CUBE,RISE} from './layout'
const H=Math.PI/2,M=Math.PI,A=R.art
export const smooth=t=>t*t*(3-2*t)
const unit=t=>clamp(t,0,1),ease=(t,a=0,b=1)=>smooth(unit((t-a)/(b-a)))
const span=(a,b,n,u)=>a+(mod(b-a+n/2,n)-n/2)*u
const gold=0xffa330,amber=0xff8a1e,green=0x7dff9a,red=0xff2516
function lit(o,p,c=gold,filter){
 let g=P[o]
 if(!g||g.userData.color===c&&g.userData.p===p)return
 g.userData.color=c;g.userData.p=p;lightPart(o,c,p,filter)
}
// Soft shadow bars painted on the two plaster screens
let decals
function bars(){
 if(decals)return decals
 const pool=canvas(256,256,(c,w,h)=>{
  let g=c.createRadialGradient(w*.5,h*.62,0,w*.5,h*.62,w*.62)
  g.addColorStop(0,'rgba(255,190,110,.95)');g.addColorStop(.5,'rgba(255,140,60,.35)');g.addColorStop(1,'rgba(255,120,40,0)')
  c.fillStyle=g;c.fillRect(0,0,w,h)
 })
 decals=[[],[]];const pools=[]
 for(let k=0;k<2;k++){
  let glow=new T.Mesh(new T.PlaneGeometry(2.4,2.9),new T.MeshBasicMaterial({map:pool,transparent:true,blending:T.AdditiveBlending,depthWrite:false,opacity:0}))
  P.case.add(glow);pools.push(glow)
  for(let j=0;j<4;j++){
   let m=new T.Mesh(new T.PlaneGeometry(PITCH*1.02,1),new T.MeshBasicMaterial({color:0x1a0d06,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}))
   P.case.add(m);decals[k].push(m)
  }
 }
 // k=0: the front hook throws columns onto the screen facing the front
 pools[0].position.set(AX-1.2,AY-.02,2.45);pools[0].rotation.set(H,0,0)
 pools[1].position.set(AX-.02,AY-1.2,2.45);pools[1].rotation.set(H,-H,0,'YXZ')
 for(let j=0;j<4;j++){
  decals[0][j].rotation.set(H,0,0)
  decals[1][j].rotation.set(H,-H,0,'YXZ')
 }
 decals.pools=pools
 return decals
}
function theatre(s,b,u,a){
 const d=bars()
 for(let k=0;k<2;k++){
  let on=mix(+(b.lamp===k+1),+(s.lamp===k+1),u),prof=R.wall(s.stacks,k),old=R.wall(b.stacks,k)
  d.pools[k].material.opacity=on*.5
  let match=R.same(prof,k?A.rows:A.cols)
  for(let j=0;j<4;j++){
   let h=mix(old[j],prof[j],u)*CUBE+.02,m=d[k][j]
   m.visible=h>.03&&on>.5
   m.scale.y=h
   m.material.color.setHex(match?0x1c0c03:0x0b0402)
   let off=-.28-PITCH*j
   if(k===0)m.position.set(AX+off,AY-.022,AZ+h/2)
   else m.position.set(AX-.022,AY+off,AZ+h/2)
  }
 }
 // Blocks fill each stack in socket order; spares wait in their own tray places.
 // All blocks look alike, so a move only needs the right set of places.
 const places=st=>{
  let q=[];st.stacks.forEach((h,i)=>{for(let l=0;l<h;l++){let [x,y]=cellxy(i);q.push([x,y,AZ+.012+l*CUBE])}})
  for(let k=q.length;k<A.blocks;k++)q.push(tray(k))
  return q
 }
 const B=places(b),S=places(s),key=p=>p.map(v=>v.toFixed(3)).join()
 let open=new Map(S.map(p=>[key(p),p])),go=Array(A.blocks)
 B.forEach((p,k)=>{if(open.has(key(p))){go[k]=p;open.delete(key(p))}})
 let rest=[...open.values()]
 for(let k=0;k<A.blocks;k++){
  if(!go[k])go[k]=rest.shift()
  let p0=B[k],p1=go[k],moved=key(p0)!==key(p1)
  P['blk'+k].position.set(mix(p0[0],p1[0],u),mix(p0[1],p1[1],u),mix(p0[2],p1[2],u)+(moved?.9*Math.sin(M*u):0))
 }
}
const hookAt=i=>P['hook'+i].position
function lantern(s,b,u,t){
 let p0=hookAt(b.lamp),p1=hookAt(s.lamp),o=P.lantern
 o.position.lerpVectors(p0,p1,u)
 if(b.lamp!==s.lamp)o.position.z+=1.4*Math.sin(M*u)+.3*Math.sin(M*u)*(Math.max(p0.z,p1.z)-Math.min(p0.z,p1.z))
 o.rotation.y=b.lamp!==s.lamp?.18*Math.sin(TAU*u):0
 P.flame.visible=!!s.lit||!!b.lit&&u<1
}
export function glow(s){return s.lit?4.2:0}
function town(s,b,t,u,a){
 let path=R.route(s.tape),i=s.man,j=b.man
 let [x0,y0]=cellp(j),[x1,y1]=cellp(i)
 let hop=a.k==='go'?.08*Math.sin(M*u):0
 P.man.position.set(mix(x0,x1,u),mix(y0,y1,u)+hop,.15+hop)
 let n=s.tape.length,nb=b.tape.length
 for(let k=0;k<14;k++)for(let l=0;l<4;l++){
  let on=a.k==='rewind'?(k<nb&&b.tape[k]===l&&u<1-k/nb*.9):k<n&&s.tape[k]===l&&(a.k!=='go'||k<n-1||u>.45)
  P['hole'+k+'_'+l].visible=on
 }
 P.needle.position.x=RX(a.k==='rewind'?mix(nb,0,u):mix(nb,n,u))
 P.rewind.rotation.z=a.k==='rewind'?-TAU*2*u:0
 lit('minilamp',s.lit?1.5:0,gold,['lamp'])
 for(let l=0;l<4;l++){
  let pressed=a.k==='go'&&a.i===l
  P['btn'+l].position.z=.1-(pressed?.04*Math.sin(M*u):0)
  lit('btn'+l,R.walking(s)&&s.tape.length<14?.18:0,gold,['enamel'])
 }
}
// The comb reads the ribbon one column at a time
export const beat=.42
export function playback(s,t,span){
 let n=s.tape.length,sec=t*span/1000-.5
 let col=Math.floor(sec/beat)
 return {col:col<n&&sec>=0?col:-1,frac:sec/beat-col}
}
function comb(s,b,t,a,span){
 let open=mix(b.shutter,s.shutter,ease(t,.1,.9))
 P.doorL.scale.y=1-.93*open;P.doorL.position.z=.62+.06*Math.sin(Math.PI*open)
 lit('clasp',s.lid&&!s.shutter?.0:0,gold,['amber'])
 let playing=a.k==='play'
 let {col,frac}=playing?playback(b,t,span):{col:-1,frac:0}
 P.barrel.rotation.y=playing?t*TAU*1.5:0
 for(let l=0;l<4;l++){
  let ring=col>=0&&b.tape[col]===l?Math.exp(-frac*3)*Math.sin(frac*40):0
  P['tine'+l].rotation.y=.05*ring
 }
 for(let k=0;k<14;k++)for(let l=0;l<4;l++)lit('hole'+k+'_'+l,k===col?1.6:0,amber,['soot'])
 P.lever.rotation.z=playing?-.6*Math.sin(M*Math.min(1,t*6)):0
 lit('lever',s.shutter&&!s.played?.3:0,red,['maple'])
}
function ledger(s,b,t,u,a){
 let open=mix(b.doors,s.doors,u)
 P.latch.rotation.z=-Math.PI/2*Math.min(1,open*4)
 P.eastL.rotation.y=-1.9*smooth(Math.max(0,open*1.3-.3));P.eastR.rotation.y=1.9*smooth(Math.max(0,open*1.3-.3))
 lit('latch',R.shadowed(s)&&!s.doors?1.2:0,gold,['amber'])
 for(let i=0;i<7;i++){
  P['drum'+i].rotation.x=-span(b.drums[i],s.drums[i],7,u)*TAU/7
  let n=R.count(s.drums,i),ok=R.agree(s.drums,i)
  for(let k=0;k<7;k++)lit('gem'+i+'_'+k,k<n?(ok?.9:.55):0,ok?green:amber,['amber'])
 }
}
function lid(s,b,t,a){
 let slide=mix(b.lid,s.lid,ease(t,0,.45)),rise=mix(b.lid,s.lid,ease(t,.4,1))
 P.leafL.position.x=-4.75-4.85*slide;P.leafR.position.x=4.75+4.85*slide
 P.field.position.z=-RISE*(1-rise)
 P.field.visible=rise>.001
 for(let i=0;i<3;i++)P['dial'+i].rotation.x=-span(b.dials[i],s.dials[i],10,ease(t))*TAU/10
}
export function shine(on){lit('ears',on*1.1,gold,['wheat'])}
export function pose(s,b=s,t=1,a={},span=1){
 const u=ease(t)
 town(s,b,t,u,a);theatre(s,b,u,a);lantern(s,b,u,t);ledger(s,b,t,u,a);lid(s,b,t,a);comb(s,b,t,a,span)
 let f=s.final?1:0
 for(let k=0;k<6;k++)P['petal'+k].rotation.y=-1.2*f
}
