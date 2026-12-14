import {castCity} from './city'
import {P,T,V,TAU,clamp,mix,mod,root,lightPart} from './engine'
import * as R from './logic.mjs'
const M=Math.PI,Q=M/2,S=Math.sin,C=Math.cos
export const smooth=t=>t*t*(3-2*t)
const u=(p,a=0,b=1)=>smooth(clamp((p-a)/(b-a),0,1))
const delta=(a,b,n)=>mod(b-a+n/2,n)-n/2
const angle=(a,b,k,n)=>a+delta(a,b,n)*k
const between=(a,b,t)=>a.map((v,j)=>mix(v,b[j],t))
const tone=(key,power,mat=['gold','gilt','ivory'],col=0xffb348)=>{
 let g=P[key],hash=power+'/'+col
 if(g.userData.lit===hash)return
 g.userData.lit=hash;lightPart(key,col,power,mat)
}
function enamel(key,n){
 const color=[0x151832,0xe73a24,0x17d577,0xffbe24,0x1568f8,0xdd4899,0x18dfeb,0xffe6ba][n]
 tone(key,n?.883:.08,['slate'],color)
 for(let k=0;k<3;k++)P[key+'bit'+k].visible=Boolean(n&(1<<k))
}
export const hartXY=(j,v)=>[[-1.884,1.884][j]+(v%5-2)*.536,(1.5-Math.floor(v/5))*.468]
export const dieXY=j=>[(j%5-2)*.553,(2.5-Math.floor(j/5))*.553]
export const mirrorXY=j=>[(j%5-2)*.54,(3-Math.floor(j/5))*.524]
export const weaveXY=j=>[(j%7-3)*.627,(1.5-Math.floor(j/7))*.591]
function beamline(part,from,to,height,fraction=1){
 let x=to[0]-from[0],y=to[1]-from[1]
 part.position.set(...from,height)
 part.rotation.z=Math.atan2(y,x)
 part.scale.set(Math.hypot(x,y)*fraction,1,1)
}
function cube(d){
 let dirs=[null,[0,0,1],[1,0,0],[0,1,0],[0,-1,0],[-1,0,0],[0,0,-1]]
 return new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(...[d[2],d[3],d[1]].map(i=>new V(...dirs[i]))).transpose())
}
function massPosition(s,j){
 let i=s.mass[j],held=s.carried===j
 if(i===-1)return [(j-2)*.772,-.914,held?.627:.302]
 let a=-clamp(R.torque(s.mass)*.013,-.148,.148),x=R.arms[i]*.536
 return [x*C(a)+.179*S(a),.414+x*S(a)-.179*C(a)-.158,held?.627:.42]
}
function heavens(s,b,k,a){
 for(let j=0;j<14;j++){
  let from=b.planets.indexOf(j),to=s.planets.indexOf(j)
  let w=from===to?(from<8?0:1):a.i
  let x=(w*2-1)*1.574/Math.SQRT2
  let phi=(R.wheels[w].indexOf(from)+(from===to?0:a.n*k))*M/4
  P['planet'+j].position.set(x+1.574*S(phi),1.574*C(phi),.231)
 }
}
let sun,spot,flash
function projectSun(s,b,k,rise,f){
 if(!sun){
  const emit=new T.MeshBasicMaterial({color:0xffc560,transparent:true,opacity:.43,blending:T.AdditiveBlending,depthWrite:false})
  sun=new T.Mesh(new T.CylinderGeometry(.056,.011,1,16).translate(0,.5,0),emit)
  spot=new T.Mesh(new T.SphereGeometry(.064,18,15),new T.MeshBasicMaterial({color:0xffe094}))
  flash=new T.PointLight(0xffac37,1.3,1.1)
  root.add(sun,spot,flash)
 }
 sun.visible=spot.visible=flash.visible=rise>=.999&&f<.41
 if(!sun.visible)return
 const [l,r]=between(b.angle,s.angle,k)
 let src=new V(0,0,5.828),dst=new V((l+r)*.145,4.36,6.14+.172*(l-r))
 let dir=dst.clone().sub(src).normalize()
 P.gimbal.rotation.z=-Math.atan2(dir.x,dir.y)
 P.objective.rotation.x=-Q+Math.asin(dir.z)
 let beam=new T.Raycaster(src,dir,.28,7)
 let hit=beam.intersectObject(P.lid,true)[0]
 // Light terminates on the first piece of the instrument in its path.
 if(hit)dst.copy(hit.point)
 sun.position.copy(src)
 sun.quaternion.setFromUnitVectors(new V(0,1,0),dir);sun.scale.y=dst.distanceTo(src)
 spot.position.copy(dst)
 flash.position.copy(dst).addScaledVector(dir,-.16)
}
const maskColours=['poppy','mint','neel']
export function pose(s,b=s,t=1,a={}) {
 let k=smooth(t),pulse=S(M*t),m=(x,y)=>mix(x,y,k),state=name=>m(b[name],s[name]),pair=(name,j)=>m(b[name][j],s[name][j])
 let r=state('drawer'),lid=state('lid'),open=state('doors'),f=state('final')
 castCity(between(b.city,s.city,k),state('folio'))
 P.rewind.rotation.z=0
 for(let i=0;i<5;i++){
  P['hook'+i].rotation.z=0
  for(let d of [-1,1])P['cast'+i+'_'+d].position.z=i===4?.059:.047
 }
 tone('fob',R.woven(s)&&!s.folio?.952:0,['madder','brick','ivory'])
 P.drawer.position.y=-2.859-r*2.062
 P.bar.position.y=-.178*m(+R.home(b),+R.home(s))
 for(let j=0;j<4;j++)P['windrose'+j].position.z=.325-(a.name==='move'&&a.i===j?.042*pulse:0)
 for(let j=0;j<2;j++){
  let d=R.side(j),x=pair('pull',j)
  P['hart'+j].position.set(...between(hartXY(j,b.hart[j]),hartXY(j,s.hart[j]),k),.367)
  tone('oasis'+j,s.hart[j]===[4,0][j]?.93:0,['gilt','ivory','saffron'])
  let dock=pair('docked',j)
  let key=P['key'+d]
  let home=[1.34*d,-2.859-2.062*r+.966,1.28]
  let reach=u(t,.122,.527),depart=u(t,.657,.876)
  let point=dock===0?home:dock===1?[(4.61+3.24*x)*d,0,4.713]:
   [d*(1.34+5.079*reach-1.809*depart),home[1]-.219*u(t,.004,.155)+4.174*u(t,.394,.719),mix(home[2],5.369,u(t,0,.48))+.411*S(t*M)-.656*u(t,.851,1)]
  key.position.set(point[0],point[1]-P.drawer.position.y,point[2]-.979)
  for(let i=0;i<3;i++){
   let o=P['ward'+d+'_'+i]
   const latch=b.opened[j]!==s.opened[j]?u(t,0,.117):k
   o.rotation.z=-angle(b.ward[j][i],s.ward[j][i],latch,8)*M/4
   if(a.name==='ward'&&a.i===3*j+i&&a.twist)o.rotation.z=-b.ward[j][i]*M/4-mix(a.twist,a.n*M/4,latch)
  }
  tone('key'+d,s.opened[j]?.21:0,['amber','saffron','gilt'])
  let progress=b.opened[j]===s.opened[j]?s.opened[j]:u(t,.456,.982)
  for(let i=0;i<18;i++){
   const q=P['tambour'+d+'_'+i],y=(i-8.5)*.148,dir=Math.sign(y)
   const h=Math.abs(y)+progress*1.717,r=.186,l=Math.max(0,h-1.319),phi=Math.min(Q,l/r)
   q.position.y=dir*(Math.min(h,1.319)+r*S(phi))
   q.position.z=.686-r*(1-C(phi))-Math.max(0,l-Q*r)
   q.rotation.x=-dir*phi
   q.visible=progress<1
  }
  P[j?'lightbox':'scale'].visible=progress>0
  let win=j?s.glass===2:R.balanced(s)
  tone('witness'+d,win?1.84:s.opened[j]?.25:0,['mint'],0x36ffba)
  tone('stop'+d,(j?R.lit(s):R.landed(s))?1.71:0,['saffron','mint'],j?0x44fed1:0xff8121)
  P['pawl'+j].rotation.z=-d*pair('pawl',j)*Q
  P['pawl'+j].position.y=-d*(1.319-.049*pair('pawl',j))
  tone('pawl'+j,win&&!s.pawl[j]?1.3:s.pawl[j]?.38:0)
  P['handle'+d].rotation.x=-.71*x
  tone('handle'+d,R.shaded(s)&&!s.pull[j]?.41:0)
  P['drawerTrack'+d].position.y=-1.879-r*.902
  P['runnerBack'+d].position.y=r*.705
  for(let v of [-1,1]){
   P['boot'+d+'_'+v].position.z=.825-.806*u(x,.379,.901)
   let id='cross'+d+'_'+v,dx=.113+.81*x,theta=Math.acos(dx/1.027)
   P[id+'guide1'].position.x=dx*4
   for(let i=0;i<=4;i++){
    if(i<4)P[id+'pin'+i].position.x=dx*(i+.5)
    for(let q of [-1,1]){
     if(i<4){
      let o=P[id+'a'+i+'_'+q]
      o.position.x=dx*(i+.5);o.rotation.z=q*theta
     }
     P[id+'end'+i+'_'+q].position.set(dx*i,q*1.027*S(theta)/2,0)
    }
   }
  }
  P['tower'+d].position.x=d*(4.61+3.24*x)
  P['tray'+d].position.x=d*(1.94+3.24*x)
  P['runner'+d].position.x=d*(1.938+3.24*x)
  for(let i=0;i<2;i++)P['bridge'+d+'_'+i].position.x=d*(4.446+(i+1)*1.227*x)
  for(let q of [-1,1])for(let r=0;r<2;r++)P['outrigger'+d+'_'+q+'_'+r].position.x=d*(2.584+1.944*r+x*(r===0?1.72:1.42))
  for(let r=0;r<4;r++)P['bearing'+d+'_'+r].position.z=.02*r+.731*(r+1)*lid
  P['sled'+d].position.z=.157+2.924*lid
  P['track'+d+'_1'].position.y=1.325+2.629*lid
  P['track'+d+'_2'].position.y=5.539*lid
  P['door'+d].position.x=3.206*d*open
  P['keeper'+d].position.y=(pair('cams',j)-1)*.172
  let fin=pair('fin',j),spire=P['fin'+d]
  let pickup=fin===0?0:fin===1?1:u(t,.19,.873)
  let seatY=P['keeper'+d].position.y
  let px=mix(P['tower'+d].position.x,d*.81,pickup)
  let py=mix(-1.909,seatY,pickup)
  let pz=fin===0?6.17:fin===1?4.314:6.17+.536*u(t,0,.235)-2.392*u(t,.457,1)
  spire.rotation.z=fin*TAU
  let withdraw=open===0?0:open===1?1:u(t,0,.17)
  if(withdraw){
   px=mix(px,d*7.85,u(t,.147,.889));py=mix(py,-1.909,u(t,.147,.889))
   pz+=2.52*u(t,.015,.246)-.664*u(t,.784,1)
   P['door'+d].position.x=d*3.206*u(t,.234,1)
  }
  spire.position.set(px-P['tower'+d].position.x,py,pz)
  tone('fin'+d,s.lid&&!s.fin[j]?.53:0,['mint','madder'],j?0xff3530:0x25ffd3)
  P['skirt'+d].position.z=4.14-.439*u(lid,.09,.497)
  let wing=b.wing[j]===s.wing[j]?s.wing[j]:u(t,.48,1)
  P['wing'+d].rotation.set(.442-.28*wing-.117*f,d*(.092-.092*wing),d*(-.217+1.691*wing+.528*f),'ZYX')
  for(let j=0;j<9;j++){
   let q=j/8,alpha=clamp((f-.286*q)*1.41,0,1)
   P['flight'+d+'_'+j].rotation.z=d*mix(-4.49+.188*q,-2.689+1.124*q,smooth(alpha))
  }
  tone('clasp'+d,.15*(+s.rise)+.95*wing,['madder'],0xff5112)
 }
 P.beam.rotation.z=m(-clamp(R.torque(b.mass)*.013,-.148,.148),-clamp(R.torque(s.mass)*.013,-.148,.148))
 for(let j=0;j<5;j++){
  let q=between(massPosition(b,j),massPosition(s,j),k)
  if(b.mass[j]!==s.mass[j])q[2]+=.22*pulse
  P['mass'+j].position.set(...q)
  tone('mass'+j,s.carried===j?.63:0,['gold','brass'])
  tone('hook'+j,s.carried!==-1?.48:0,['gold','ivory'])
 }
 for(let i=0;i<3;i++){
  let o=P['mask'+i],b0=b.mask[i],v=s.mask[i],flip=(v>=4)!==(b0>=4)
  o.position.z=.139+(flip?.306*pulse:0)
  if(flip){
   let axis=new V(0,1,0)
   o.quaternion.setFromAxisAngle(axis,M*k).multiply(new T.Quaternion().setFromEuler(new T.Euler(0,b0>=4?M:0,-b0*Q,'ZYX')))
  }else o.rotation.set(0,v>=4?M:0,-angle(b0,v,k,4)*Q,'ZYX')
  tone('mask'+i,s.opened[1]?.322:0,[maskColours[i]],[0xff3625,0x45ffaf,0x169eff][i])
  tone('dieLight'+i,s.die[4]&(1<<i)?1.02:0)
 }
 let output=R.panes(t<.48?b.mask:s.mask),witness=R.panes(R.patterns[Math.min(1,s.glass)])
 for(let i=0;i<9;i++){enamel('light'+i,output[i]);enamel('sample'+i,witness[i])}
 for(let j=0;j<2;j++)tone('panel'+j,s.glass>j?1.7:0,['madder','viridian'],0xffd564)
 let len=m(b.thread.length,s.thread.length)-1,path=b.thread.length>s.thread.length?b.thread:s.thread
 for(let j=0;j<28;j++){
  let q=P['pin'+j],n=s.thread.indexOf(j),last=n===s.thread.length-1
  tone(q.name,last?1.1:n!==-1?.39:0,['malachite','madder','viridian','saffron'],last?0xffbc36:0xff870b)
  q.position.z=.196+(last?.029:0)
  if(j===27)continue
  let o=P['silk'+j]
  o.visible=len>j
  if(o.visible){
   beamline(o,weaveXY(path[j]),weaveXY(path[j+1]),.298,Math.min(1,len-j))
   o.scale.x/=.627
  }
 }
 for(let j=0;j<2;j++)P['spool'+j].rotation.y=(1-j*2)*len*.877
 let moving=s.die[0]!==b.die[0],p=between(dieXY(b.die[0]),dieXY(s.die[0]),.5+.5*(S(k*Q)-C(k*Q)))
 P.die.position.set(...p,.376+(moving?.277*(S(k*Q)+C(k*Q)-1):0))
 P.die.quaternion.copy(cube(b.die)).slerp(cube(s.die),k)
 for(let i=0;i<30;i++)tone('flag'+i,(s.die[4]&(1<<R.stars.indexOf(i)))&&R.stars.includes(i)?.731:i===4&&s.die[4]===7?.477:0)
 for(let i=0;i<12;i++)P['reflector'+i].rotation.z=(1-2*pair('mirror',i))*M/4
 for(let j=0;j<2;j++){
  let {path,exit,ok}=R.trace(s.mirror,j),edge=[(exit[0]-2)*.54,(3-exit[1])*.524]
  let points=[[(j*2-1)*1.08,-1.879],...path.map(mirrorXY),[clamp(edge[0],-1.43,1.43),clamp(edge[1],-1.87,1.87)]]
  for(let k=0;k<28;k++){
   let g=P['beam'+j+'_'+k]
   g.visible=k<points.length-1&&(!a.name||a.name!=='reflector'||t>.58)
   if(g.visible)beamline(g,points[k],points[k+1],.182+j*.014)
  }
  tone('finish'+j,ok?1.386:0,['mint','saffron','ivory'],j?0x09ffcf:0xff8810)
  for(let i of R.lenses[j])tone('target'+i,path.includes(i)?1.86:0,['mint','saffron'],j?0x27ffdc:0xffbe24)
 }
 for(let j=0;j<3;j++)P['drum'+j].rotation.z=-angle(b.drum[j],s.drum[j],k,12)*M/6
 if(a.name==='drum'&&a.twist)P['drum'+a.i].rotation.z=-b.drum[a.i]*M/6-m(a.twist,a.n*M/6)
 tone('play',R.aligned(s.drum)?.639:0)
 let song=a.name==='play'&&t<1?6*t:-1
 P.needle.rotation.z=song<0?M/12:-song*M/3
 for(let i=0;i<12;i++)tone('voice'+i,song>=0&&Math.floor(song)*2===i?2.3:0)
 for(let j=0;j<6;j++){
  tone('beat'+j,s.music.length>j?1.536:0,['saffron'])
  if(j===5)continue
  let pulse1=a.name==='note'&&a.i===j&&t<1
  P['chime'+j].rotation.x=pulse1?.281*S(t*9.42)*(1-t):0
  tone('tune'+j,pulse1?1.28:0)
  P['slider'+j].position.x=(j%2?1:-1)*pair('cams',j+2)*.4
 }
 P.lid.position.y=5.539*lid
 tone('pendant',R.ready(s)&&s.rise?1.65:s.music.length===6&&!s.lid?.91:.04,['madder'],0xff3614)
 heavens(s,b,k,a)
 let rise=state('rise')
 for(let j=0;j<4;j++)P['ram'+j].position.z=.006+rise*(j+1)*.5125
 P.lantern.position.z=.017+2.05*rise
 for(let j=0;j<12;j++)P['lotus'+j].rotation.x=(j%2?1.48:1.22)*u(rise,.43,.98)+.27*f
 P.gimbal.rotation.z=0;P.objective.rotation.x=-Q
 P.sunbird.rotation.y=.0
 P.aureole.rotation.z=-.746*f
 for(let i=-9;i<=9;i++){
  P['quill'+i].rotation.z=-i*(.1465+.009*f)
  tone('quill'+i,f*1.39,['onyx','lapis'],0xff7712)
 }
 for(let i=-8;i<8;i++)tone('covert'+i,f*.73,['garnet','madder'])
 P.dais.rotation.z=.73*f
 tone('aureole',1.16+1.78*f,['topaz'],0xffac36)
 // Opaque layers can be culled only while entirely seated.
 P.orrery.visible=open>.001
 P.floor.visible=state('folio')>.001
 for(let i=0;i<2;i++){
  let d=R.side(i)
  P['tray'+d].visible=pair('pull',i)>.0001
  P['runner'+d].visible=pair('pull',i)>.0001
 }
 if(s.rise||sun){
  // A local-space ray so orbiting the camera cannot alter the optical path.
  let x=root.parent.rotation.y;root.parent.rotation.y=0
  let r=root.rotation.x;root.rotation.x=0;root.parent.updateMatrixWorld(true)
  projectSun(s,b,b.wing.join()===s.wing.join()?k:u(t,0,.44),rise,f)
  root.rotation.x=r;root.parent.rotation.y=x
 }
}


// A blocked movement has a small amount of physical play before the stop bites.
// Restore the seated transform each frame so it never accumulates drift.
export function resist(s,{name,i,n=1},t){
 pose(s)
 const e=Math.sin(Math.PI*t)*Math.sin(2.48*Math.PI*t)*Math.exp(-t*1.4)
 switch(name){
 case 'move':P['windrose'+i].position.z-=e*.06;break
 case 'hook':P['hook'+i].rotation.z=e*.149;break
 case 'zero':P.rewind.rotation.z=e*.21;break
 case 'slide':
  if(i<2)P['keeper'+R.side(i)].position.y+=n*.048*e
  else P['slider'+(i-2)].position.x+=n*(i%2?1:-1)*.073*e
  break
 case 'roll':{
  let d=i-s.die[0],right=Math.abs(d)==1
  P.die.position.z+=Math.abs(e)*.049
  P.die.quaternion.premultiply(new T.Quaternion().setFromAxisAngle(right?new V(0,1,0):new V(1,0,0),Math.sign(d)*.169*e))
  break}
 case 'cast':P['cast'+i+'_'+n].position.z-=e*.044;break
 case 'play':P.needle.rotation.z+=.122*e;break
 case 'pin':P['pin'+i].position.z-=.125*e;break
 case 'beam':P.gimbal.rotation.z+=e*n*.083;break
 }
}
