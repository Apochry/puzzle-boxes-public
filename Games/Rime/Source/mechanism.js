import {T,P,clamp,mix,mod,TAU,lightPart} from './engine'
import * as R from './logic.mjs'
const H=Math.PI/2,M=Math.PI,A=R.art
export const smooth=t=>t*t*(3-2*t)
const unit=t=>clamp(t,0,1),ease=(t,a=0,b=1)=>smooth(unit((t-a)/(b-a)))
const span=(a,b,n,u)=>a+(mod(b-a+n/2,n)-n/2)*u
const gold=0xffa330,blue=0x54edff,red=0xff2516
function lit(o,p,c=gold,filter){
 let g=P[o]
 if(g.userData.color===c&&g.userData.p===p)return
 g.userData.color=c;g.userData.p=p;lightPart(o,c,p,filter)
}
function carry(o,parent,x,y,z,rx=0,rz=0){
 if(o.parent!==parent)parent.add(o)
 o.position.set(x,y,z);o.rotation.set(rx,0,rz,'ZYX')
}
function masks(s,b,t,u){
 for(let i=0;i<2;i++){
  let d=i*2-1,order=s.plates.indexOf(i),o=P['plate'+i],a=-H*span(b.tilt[i],s.tilt[i],4,u),z=.222+.152*order
  const parent=order<0?P['desk'+(3-2*i)]:P.rear
  o.userData.hand=mix(+b.hand.includes(i),+s.hand.includes(i),u)
  lit('plate'+i,o.userData.hand*.056,i?blue:gold,['gold','silver','garnet','sea'])
  o.userData.seat={parent,z:order<0?.165:z,a:order<0?0:a}
  if(!o.userData.hand){
   if(o.userData.floating){o.traverse(m=>{if(m.isMesh)m.castShadow=true});o.userData.floating=false}
   carry(o,parent,0,0,order<0?.165:z,0,order<0?0:a)
   o.scale.setScalar(1)
  }
  P['lever'+i].rotation.z=a
  P['block'+i].position.x=d*(1.416+mix(b.bolt[i],s.bolt[i],u)*.728)
  lit('block'+i,s.phrase===5&&!s.bolt[i]?1.71:0,blue,['ice'])
  for(let j=0;j<5;j++)lit('light'+i+'_'+j,j<s.phrase?.475:0,blue,['navy'])
 }
 for(let i=0;i<25;i++)lit('pin'+i,R.aligned(s)&&A.code.slice(0,s.phrase).includes(i)?.324:0,blue,['enamel'])
}
// A switch has two conjugate arcs. Enter at the midpoint of an edge and leave tangentially.
const dx=[0,1,0,-1],dy=[1,0,-1,0]
function ride(trip,v,success){
 const L=trip.length,r=.5295
 let id=clamp(Math.floor(v),0,L-1),t=unit(v-id),{i,d,out,rails,stops,bad}=trip[id]
 let x=(i%6-2.5)*2*r,y=(1.5-Math.floor(i/6))*2*r,theta=(1-d)*H
 if(v<0){x=-3.177+.358*v;y=1.5885}
 else if(v>=L&&success){x=3.177+.358*(v-L);y=-1.5885;theta=0}
 else if(d===out){
  x+=r*dx[d]*(2*t-1);y+=r*dy[d]*(2*t-1)
 }else{
  let c=Math.cos(t*H),a=Math.sin(t*H)
  x+=r*((a-1)*dx[d]+(1-c)*dx[out])
  y+=r*((a-1)*dy[d]+(1-c)*dy[out])
  theta+=(mod(out-d,4)===1?-1:1)*H*t
 }
 return {x,y,theta,id,t,rails,bad,stops:stops.slice(0,stops.length-Number(t<.43&&stops.at(-1)===i))}
}
const switchAngle=v=>v===2?H:0
function tracks(s,b,t,u,a){
 let route=R.travel(s.rails),L=route.trip.length,driving=a.k==='train',w
 if(driving){
  let p=s.run?t:Math.min(t/.728,(1-t)/.206,1)
  w=ride(route.trip,p*(L+(s.run?2:1))-1,s.run)
 }
 let now=w?.rails||(b.run?route.trip.at(-1).rails:s.rails)
 for(let j=0;j<24;j++){
  let angle=switchAngle(now[j])
  if(!driving&&!b.run)angle=mix(switchAngle(b.rails[j]),angle,u)
  if(w){
   let prev=route.trip[w.id-1]
   if(prev&&prev.i===j&&A.flip.includes(j))angle=mix(switchAngle(prev.v),angle,ease(w.t,0,.56))
  }
  P['switch'+j].rotation.z=angle
 }
 for(let j=0;j<4;j++){
  let litNow=w?w.stops.includes(A.stops[j]):s.run
  lit('stop'+j,litNow?.501:0,w?.bad?red:gold)
  lit('station'+A.stops[j],litNow?.51:0,w?.bad?red:gold)
 }
 for(let i=0;i<2;i++){
  let d=i*2-1,rise=mix(b.trays[i],s.trays[i],ease(t,0,.353)),out=mix(b.trays[i],s.trays[i],ease(t,.321,1))
  let r=rise*1.07,z=4.872+r,x=d*out*4.334
  P['track'+i].position.set(2.026*d+x,0,z)
  for(let j of [-1,1]){
   P['brace'+d+j].position.set(3.787*d+x*.15,2.427*j,4.576+r)
   for(let k=0;k<3;k++)P['slider'+d+j+k].position.set(d*(1.952+.066*k)+x*k/2,2.433*j,4.53+.049*k+r)
  }
  lit('pull'+i,s.run&&!driving&&!s.trays[i]?.465:0,blue,['enamel','ivory'])
  if(i){
   P.train.position.set(w?w.x:s.run?3.535+x:-3.535,w?w.y:s.run?-1.588:1.588,z+.374)
   P.train.rotation.z=w?.theta||0
  }
 }
}
function sewing(s,b,t){
 let z=mix(b.lace,s.lace,ease(t,0,.216))*1.72,y=mix(b.lace,s.lace,ease(t,.226,.696))*-5.963
 P.lace.position.set(0,y,4.141+z)
 for(let i of [-1,1])P['tongue'+i].position.set(i*3.919,y*.51,3.943+z)
 const thread=R.stitched(s.thread),done=R.loop(s.thread)
 for(let i=0;i<R.lace.edges.length;i++)P['thread'+i].visible=thread.has(i)
 for(let i=0;i<40;i++)lit('peg'+i,s.thread.at(-1)===i?1.27:s.thread.includes(i)?.312:0,i?gold:red)
 R.lace.cells.forEach((arr,i)=>{
  const n=R.lace.clues[i],q=arr.filter(e=>thread.has(e)).length
  let lift=mix(b.lace,s.lace,ease(t,.37+(i%7)*.043,.712+(i%7)*.043))
  P['spindle'+i].position.z=.173+.325*Math.sin(M*lift)
  P['bob'+i].rotation.x=M*lift
  const chosen=s.book.includes(i)
  lit('bob'+i,lift>.21||n<0?0:q>n?.691:q===n?.272:0,q>n?red:blue,['navy','ivory'])
  lit('face'+i,chosen?.46:0,gold,['black','gold','brass'])
 })
 lit('shuttle',done&&!s.lace?.48:0,gold,['ruby','ivory'])
}
const cell=i=>i===6?[0,0]:[1.637*Math.sin(TAU*i/6),1.637*Math.cos(TAU*i/6)]
function garden(s,b,t,a){
 let y=mix(b.lace,s.lace,ease(t,.671,1)),bloom=R.spring(s),done=bloom&&!R.spring(b)
 let p=done?ease(t,.452,1):bloom?1:0,v=done?ease(t,0,.427):ease(t)
 let spring=mix(b.final,s.final,ease(t,.18,.99))
 P.garden.position.z=2.734+2.566*y+.95*spring
 for(let d of [-1,1])for(let j of [-1,1])P['lift'+d+j].scale.z=1+3.1*y+1.43*spring
 for(let i=0;i<3;i++){
  P['lidlet'+i].rotation.x=-1.964*p
  P['drive'+i].rotation.z=a.k==='drive'&&a.i===i?-TAU/3*a.n*v:0
 }
 for(let i=0;i<7;i++){
  for(let j of [i,(i+3)%7])P['legend'+i+'_'+j].visible=R.printed(s.book[i])===j
  let j=b.buds.indexOf(i),k=s.buds.indexOf(i),[x,y]=cell(j),z=.273
  if(j!==k){
   let [cx,cy]=cell(a.i*2),[ex,ey]=cell(a.i*2+1),ox=(cx+ex)/3,oy=(cy+ey)/3,r=-TAU/3*a.n*v
   ;[x,y]=[ox+(x-ox)*Math.cos(r)-(y-oy)*Math.sin(r),oy+(x-ox)*Math.sin(r)+(y-oy)*Math.cos(r)]
   z+=.192*Math.sin(v*M)
  }
  P['bud'+i].position.set(x,y,z)
  for(let q=0;q<8;q++){
   let n=P['leaf'+i+'_'+q],r=1.039*p+spring*.438
   n.rotation.x=-r;n.position.z=.274+.169*Math.sin(r);n.position.x=-Math.sin(n.rotation.z)*.18*(1-Math.cos(r));n.position.y=Math.cos(n.rotation.z)*.18*(1-Math.cos(r))
  }
  P['heart'+i].position.z=.47-.064*p-.014*spring
  lit('heart'+i,.139*p+.285*spring,gold,['garnet','velvet'])
 }
 lit('release',p&&!s.harvest?.572:0,gold,['amber'])
 P.hart.rotation.z=-.217*spring
 P.head.rotation.z=.561;P.head.rotation.y=-.056+.173*spring
 lit('hart',.122*spring,gold,['gold','amber','ice'])
}
export function pose(s,b=s,t=1,a={}){
 // The opaque closed lid fully covers these beds. Restore them before the first millimetre of travel.
 P.garden.visible=P.lace.visible=P.track0.visible=P.track1.visible=P.train.visible=!!s.roof
 const u=ease(t),at=(x,y)=>mix(x,y,u)
 P.wing0.rotation.x=at(b.desk,s.desk)*H
 P.lid.position.y=at(b.roof,s.roof)*7.229
 for(let i=0;i<3;i++){
  P['dial'+i].rotation.z=-span(b.time[i],s.time[i],12,u)*TAU/12
  for(let d of [-1,1])P['runner'+d+'_'+i].position.y=P.lid.position.y*i/2
  let j=b.ice[i],k=s.ice[i]
  P['skate'+i].position.set(-.475+(at(j%6,k%6)-2.5)*.632,(2-at(Math.floor(j/6),Math.floor(k/6)))*.637,.224+(a.k==='resetIce'?.312*Math.sin(t*M):0))
  lit('goal'+i,A.goals[i]===k?.477:.078,blue)
 }
 for(let i=0;i<2;i++){
  let o=P['clasp'+i]
  o.rotation.z=H*at(b.latch[i],s.latch[i]);o.position.z=.388-.064*at(b.latch[i],s.latch[i])
  lit('clasp'+i,!s.latch[i]&&R.noon(s)?.917:0,blue,['ice','enamel'])
  P['wing'+(3-2*i)].rotation.x=at(b.wings[i],s.wings[i])*H
  let j=b.men[i],k=s.men[i]
  P['pawn'+i].position.set(-.866+(at(j%7,k%7)-3)*.854,(1.5-at(Math.floor(j/7),Math.floor(k/7)))*.839,0)
  for(let q=1;q<=2;q++)lit('haven'+i+q,s.port===q-1?.519:0,q===1?blue:gold)
  lit('knob'+(3-2*i),s.port===2&&!s.wings[i]?.25:0,gold)
 }
 P.boss.position.z=.21-(a.k==='boss'?.095*Math.sin(u*M):0)
 lit('boss',s.harvest?R.same(s.time,R.hours)?.958:0:s.latch.every(Boolean)?.731:0,red,['ruby'])
 for(let i=0;i<16;i++){
  for(let j=0;j<4;j++){
   let o=P['tier'+i+'_'+j],f=unit(at(b.grove[i],s.grove[i])-j)
   o.visible=f>.004;o.scale.setScalar(Math.max(.001,f))
  }
  if(A.sights[i])lit('eye'+i,R.sight(s.grove,i)===A.sights[i]&&R.unique(s.grove,i%4+(i>=8?4:0))?.42:0,blue)
 }
 masks(s,b,t,u)
 for(let i=0;i<5;i++){
  let active=a.k==='ring'&&a.i===i
  P['chime'+i].rotation.x=-H+(active?.692*Math.sin(TAU*t)*Math.sin(M*t):0)
  lit('chime'+i,active?Math.sin(M*t)*.7:0,gold)
 }
 for(let i=0;i<10;i++)lit('beat'+i,i<s.song?1.68:s.bolt.every(Boolean)&&i===s.song?.49:.031,R.weave[i]?blue:gold,['amber','ice','silver','gold'])
 tracks(s,b,t,u,a);sewing(s,b,t);garden(s,b,t,a)
}
