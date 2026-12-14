import {P,clamp,mix,TAU,lightPart} from './engine'
import * as R from './logic.mjs'
const Q=Math.PI/2,S=Math.sin,C=Math.cos,sides=[-1,1],lerp=(a,b,t)=>mix(+a,+b,t)
const within=(t,a=0,b=1)=>clamp((t-a)/(b-a),0,1)
export const smooth=t=>t*t*(3-2*t)
const h0=Math.atan2(2.64,1.833),length=Math.hypot(2.64,1.833),h1=-Math.asin(2.42/length)
export function seabed(t){
 let angle=mix(h0,h1,t)
 return [2.64-length*S(angle),3.68+length*C(angle)-1.833,angle]
}
export const tile=i=>[(i%4-1.5)*1.713,(.5-Math.floor(i/4))*1.72]
export const axis=i=>i%4<2?-1:1
export const isopen=s=>R.traced(s)&&!s.drive
function tint(name,c,n,filter){lightPart(name,c,n,filter)}
export function pose(s,b=s,t=1,timer=0){
 const m=(a,c)=>lerp(a,c,t),w=(a,p=0,q=1)=>lerp(b[a],s[a],within(t,p,q)),at=(a,i)=>m(b[a][i],s[a][i])
 // Ebb and flood
 const level=i=>-.255+at('tide',i)*.195
 for(let i=0;i<8;i++){
  P['bar'+i].position.y=level(i)
  if(i<7){
   let j=P['joint'+i]
   j.visible=Math.abs(level(i)-level(i+1))<.006
   j.position.y=level(i)
  }
 }
 const opening=w('drawer')
 P.drawer.position.y=-2.302-1.709*opening
 P.drop.position.y=.095-.126*m(R.dock(b),R.dock(s))
 tint('drop',0xffbf53,m(R.dock(b),R.dock(s))*.76,['gold'])
 function collect(id,what,z0){
  let g=P[id],q=w(what)
  g.visible=q<1
  if(g.visible){
   g.position.z=z0+.971*q
   g.scale.setScalar(1-smooth(within(q,.52,1)))
  }
 }
 collect('loupe','loupe',.17)
 const sliding=m(isopen(b),isopen(s))
 for(let j=0;j<2;j++){
  P['screen'+j].position.x=(2*j-1)*(1.746+2.046*sliding)
  for(let i=0;i<10;i++){
   let glow=within(at('dots',j)-i)
   tint('dot'+j+'_'+i,0x36efe3,glow*1.93)
   if(i>0&&i<6+j){
    P['silk'+j+'_'+i].visible=glow>.45
    P['veil'+j+'_'+i].visible=glow<=.45&&!R.traced(s)
   }
  }
 }
 for(let j=0;j<10;j++){
  let extra=j===0?.509*m(R.escaped(b),R.escaped(s)):0
  let [x,y]=R.center(j,at('blocks',j))
  P['block'+j].position.set(x+extra,y,.14)
  P['block'+j].visible=true
 }
 for(let j=0;j<3;j++)P['feather'+j].rotation.z=-at('ring',j)*Q/2
 const stuck=!R.crossed(s)&&!s.shoal.some((_,j)=>R.swim(s.shoal,j)>=0)
 tint('reverse',0xff9d31,stuck?2.4:.041,['enamel','shell'])
 for(let i=0;i<6;i++){
  let a=(at('shoal',i)-3)*.444,hop=b.shoal[i]!==s.shoal[i]?S(Math.PI*t):0
  let fish=P['swim'+i]
  fish.position.set(.658*S(a),.658*C(a)-.31,.058+.193*hop)
  fish.rotation.z=-a+(i<3?0:Math.PI)
 }
 for(let j=0;j<2;j++){
  let d=2*j-1,u=at('released',j)
  P['latch'+d].position.y=-.193-.461*u
  let go=j===0?R.painted(s):R.crossed(s)
  tint('tab'+d,0xffc041,go?2:0)
  P['bung'+d].position.z=.108-.071*m(R.ready(b),R.ready(s))
  P['shaft'+d].rotation.z=-TAU*d*s.drive*(w('lid')+w('jack'))
 }
 // Brass alidade, fixed to the moving tray. Registering a sight keeps the gem alight.
 const stands=q=>R.raised(q)&&!R.ready(q)
 const elevated=m(stands(b),stands(s))
 P.sight.rotation.z=Q*elevated
 for(let j=0;j<3;j++){
  let lit=m((b.fix>>j)&1,(s.fix>>j)&1)
  tint('cup'+j,0xffae26,lit*2.5,['glass'])
  tint('pole'+j,lit>.45?0xffb526:0x28f1ff,lit*2.36+(1-lit)*elevated*3.19,['glass'])
 }
 tint('finder',0x4bffea,elevated*2.09,['glass'])
 // The moving cover is constrained to the two equal parallel arms.
 const lid=w('lid'),[offset,rise,angle]=seabed(lid)
 P.lid.position.set(0,offset,rise)
 for(let d of sides)for(let j=0;j<2;j++)P['link'+d+'_'+j].rotation.x=angle
 const turn=w('jack'),winder=P.winder
 if(!s.drive){
  if(winder.parent!==P.drawer)P.drawer.add(winder)
  winder.position.set(.64,.877,.291);winder.rotation.set(0,0,-Q)
  collect('winder','key',.291)
 }else{
  const mount=P['drive'+s.drive]
  if(winder.parent!==mount)mount.add(winder)
  let p=b.drive?1:within(t,.483,1)
  winder.visible=p>0
  winder.scale.setScalar(within(p,0,.453));winder.position.set(0,0,.201+.76*(1-p))
  winder.rotation.set(0,0,-Math.PI-TAU*(lid+turn))
 }
 // Chart, its double runners and the eight separate coasts
 let travel=m(R.spread(b),R.spread(s)),raise=smooth(within(travel,.095,.439)),apart=smooth(within(travel,.458,1))
 for(let i=0;i<2;i++){
  let d=i*2-1,g=P['bed'+i]
  g.position.set(d*3.62*apart,0,1.21*raise)
  g.visible=true
  P['bail'+i].rotation.y=-d*lerp(b.bails[i],s.bails[i],R.spread(s)?smooth(within(t,0,.081)):t)*1.04
  tint('bail'+i,0xff9b12,R.moored(s)?1.24:0,['red'])
  for(let u of sides){
   P['piston'+d+'_'+u].position.z=2.524+1.21*raise
   P['slide'+d+'_'+u].position.set(d*(3.325+1.073*apart),u*1.613,2.633+1.21*raise)
  }
 }
 for(let i=0;i<8;i++){
  P['isle'+i].rotation.z=-at('angles',i)*Q
  let k=R.beacons.indexOf(i)
  if(k<0)continue
  let intensity=lerp((b.lamps>>k)&1,(s.lamps>>k)&1,smooth(within(t,.777,1)))
  tint('lantern'+i,0xffb43b,intensity*4.1,['fire'])
  tint('lantern'+i,0xf98215,intensity*.89,['navy','red','gold'])
  tint('fire'+k,0xffbe4b,intensity*2.71)
 }
 // A real journey for the little ship, including the seam between the two beds
 let ship=P.junk
 ship.scale.setScalar(1)
 if(s.harbor<0){
  let u=w('boat')
  ship.visible=u<1
  let n=w('ship')
  ship.position.set((n-3.5)*.814,-2.679-.416*u,2.479+m(level(b.ship),level(s.ship))+u*.827)
  ship.scale.setScalar(1-smooth(within(u,.49,1)))
  ship.rotation.set(0,0,0)
 }else{
  let i=b.harbor<0?s.harbor:b.harbor,j=s.harbor,[x,y]=tile(i),[u,v]=tile(j)
  let p=b.harbor<0?t:1
  ship.visible=p>0
  const breakaway=Math.abs(s.heading-b.heading)===2?.364:s.heading!==b.heading?.231:0
  const cruise=breakaway?smooth(within(t,breakaway,1)):t
  const turn=breakaway?smooth(within(t,0,breakaway)):1
  ship.position.set(mix(x,u,cruise)+3.62*apart*axis(j),mix(y,v,cruise),3.024+1.21*raise+1.17*(1-p))
  ship.rotation.set(0,0,Q*(1-mix(b.heading,s.heading,turn)))
  ship.scale.setScalar(within(p,0,.4))
 }
 for(let j=0;j<4;j++)P['star'+j].rotation.z=-at('stars',j)*Q/2
 // Slats stay tangent to the roller, even during partial operation
 let unroll=w('shutter')
 P.lower.visible=true
 P.lift.visible=true
 P.roller.rotation.x=unroll*2.646/.496
 for(let j=0;j<18;j++){
  let y=1.04+.147*(18*unroll-j-.5),a=Math.max(0,(y-1.04)/.496)
  let reed=P['reed'+j]
  reed.position.set(0,Math.min(y,1.04)+.496*S(a),1.974+.496*C(a))
  reed.rotation.x=-a
 }
 // Paired scissor stacks. From the same value of extension solve the width, strut angles, shoes and platform.
 const h=.072+1.423*turn,dx=Math.sqrt(1.65**2-h*h)
 P.platform.position.z=2*h+.113
 for(let d of sides)for(let j=0;j<3;j++)for(let k=-1;k<2;k++){
  P['axle'+d+'_'+j+'_'+k].position.set(k*dx,d*.648,.054+j*h)
 }
 for(let d of sides)for(let j=0;j<4;j++){
  let x=(j%2===0?1:-1)*dx/2
  P['scissor'+d+'_'+j].position.set(x,d*.648,.054+h/2+(j>>1)*h)
  if(j<2)P['shoe'+d+'_'+j].position.x=x*2
  for(let k of sides)P['strut'+d+'_'+j+'_'+k].rotation.y=k*Math.atan2(h,dx)
 }
 song(turn,timer)
}
export function song(v,ms){
 for(let [name,child] of [['calf',true],['singer',false]]){
  let a=ms*.00153+(child?-.81:0),strength=within(v,.786,1)
  P[name].rotation.y=.057+.048*S(a)*strength
  for(let u of sides)P[name+'Fin'+u].rotation.x=u*((child?.176:0)-.113*S(a-.31)*strength)
  P[name+'Tail'].rotation.y=.064*S(a+.36)*strength
  tint(name,0xa2f4ff,strength*(.39+.14*S(a)),['nacre','shell','mica'])
 }
 tint('moon',0xffdaa1,.52+v*.31,['tsuki'])
}

