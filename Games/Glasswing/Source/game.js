import {T,$,P,root,scene,cam,init,render,air,opts,resize,lightPart,TAU,clamp,mix,mod,V} from './engine'
import {order,tips,all,fresh,gap,geared,torque,hook,code,song,light,goal,neighbors,nextCell,tray} from './rules'
import {audio,levels,fx,bell,shore,audioVisibility} from './sound'
import {place,height,mesh,engage,wheelIcon} from './bench'
import {teeth,fits} from './rules'
import {advice} from './hints'
const PI=Math.PI,H=PI/2,swing=H+.104,tick=PI/6,world=$('world'),file='glasswing.cabinet.1',pref='glasswing.studio.1'
const sCurve=t=>t*t*(3-2*t),f=(t,a=0,b=1)=>sCurve(clamp((t-a)/(b-a),0,1)),bump=t=>Math.sin(t*PI),short=x=>mod(x+PI,TAU)-PI,round=n=>mod(Math.round(n/H),4)
let s,prefs={sound:66,amb:43,ex:61,quality:1},ok=true,played=false
try{s=JSON.parse(localStorage.getItem(file));Object.assign(prefs,JSON.parse(localStorage.getItem(pref))||{})}catch{ok=false}
if(s?.doors?.length===4){
 played=true;s={...fresh(),...s}
 if(light(s.tree).size===16&&s.wound[0])s.done[0]=1
 if(!torque(s.bugs)&&s.wound[1])s.done[1]=1
 if(s.dial.every((k,j)=>mod(k,6)===code[j])&&s.grille===2&&s.wound[2])s.done[2]=1
 if(s.round===3)s.done[3]=1
 if(all(s.petals))s.win=1
}else s=fresh()
function save(){try{localStorage.setItem(file,JSON.stringify(album?restored:s))}catch{ok=false}}
function configure(write=true){
 opts.exposure=prefs.ex/100;opts.quality=prefs.quality;levels(prefs.sound/100,prefs.amb/100)
 if(write)try{localStorage.setItem(pref,JSON.stringify(prefs))}catch{}
 $('quality').textContent=['Light','Fine','Ultra'][prefs.quality]
 $('full').textContent=document.fullscreenElement?'Exit':'Enter'
 dirty=2
}
let original={},title=true,paused=false,blank=false,selected='',exam='',held=null,bug=-1,phrase=[],ready=false,focus=null,dirty=3,stamp=0,time=0,sceneTime=0,clip=null,current=0,finalAt=-40,album=false
const visible=(o,v)=>o.visible=!!v,home=n=>{let o=P[n],a=original[n];a.parent.add(o);o.position.copy(a.p);o.rotation.copy(a.r);o.visible=true;return o}
function shine(n,p=0,col=0x5fffd3,m=['pool','ruby','opal','ivory','amber']){
 lightPart(n,col,p,m)
}
function resetItem(n){
 let ob=home(n)
 if(n==='fork')ob.visible=!s.pin
 if(n==='grille'){
  if(s.grille===2){P.panel2.add(ob);ob.position.set(0,1.773,.277)}
  ob.visible=s.grille!==1
 }
 if(n.startsWith('post'))ob.visible=!s.posts[+n.at(-1)]
 return ob
}
const tilt=()=>clamp(-torque(s.bugs)*.036,-.32,.32)
function setAssembly(){
 dirty=3
 for(let n of ['fork','grille','post0','post1','post2','post3'])if(exam!==n)resetItem(n)
 visible(P.crown,!s.crown);visible(P.collar,!s.collar)
 P.lock.rotation.z=+s.free*PI/2
 for(let j=0;j<2;j++)P['wing'+j].rotation.y=(j?-1:1)*s.free*1.436
 for(let i=0;i<4;i++){
  let lit=s.bloom.includes(i)
  P['button'+i].position.z=.168-(lit?.029:0)
  shine('button'+i,lit?1.35:0,0xffc255,['amber','ruby'])
  let live=s.bloom.length===4
  P['dog'+i].rotation.z=i*H+s.dogs[i]*1.8
  shine('dog'+i,live&&!s.dogs[i]?.87:0,0xff7c43,['ruby'])
  shine('clasp'+i,s.dogs[i]?.59:0)
  let r=1.902*s.bolts[i]
  P['bolt'+i].position.set(-r*Math.sin(i*H),r*Math.cos(i*H),0)
  P['pawl'+i].position.z=.156*s.bolts[i]
  P['door'+i].rotation.x=H+swing*s.doors[i]
  visible(P['boot'+i],!s.boots[i])
  // The nested assembly is always present, even through the narrow joinery.
  home('panel'+i)
  if(s.away[i])place(i)
  if(exam!=='cog'+i)mesh(s,i,home('cog'+i))
  shine('socket'+i,s.wound[i]?.68:0,s.done[i]?0x4eddb4:0xb86a1c,['brass'])
  shine('hold'+i,s.done[i]?.87:0,0x68ecc7,['brass'])
  P['hold'+i].position.z=.213+(s.done[i]?.054:0)
  for(let d of [-1,1])P['tenon'+i+'_'+d].position.x=d*(1.226-(s.done[i]?.179:0))
  let o=P['bug'+i]
  o.position.x=s.bugs[i]*.319;o.position.y=0;o.rotation.z=-tilt()
  shine('bug'+i,i===bug?.7:0,0x85fff3,['gold'])
 }
 for(let i=0;i<3;i++){
  P['ring'+i].rotation.z=s.rot[i]*tick
  P['dial'+i].rotation.x=-s.dial[i]*2*tick
  shine('beat'+i,i<s.round?1.65:0)
 }
 if(!exam)engage(s,s.drive)
 shine('hub',all(s.bolts)?1.18:0)
 P.beam.rotation.z=tilt()
 let sap=light(s.tree)
 for(let i=0;i<16;i++){
  P['sap'+i].rotation.z=-s.tree[i]*H
  shine('sap'+i,s.wound[0]&&sap.has(i)?1.54:0,0x56ffbf,['opal'])
 }
 for(let i=0;i<6;i++)shine('peg'+i,bug!==-1?.54:0)
 for(let i=0;i<5;i++){shine('reed'+i);P['reed'+i].rotation.x=0}
 visible(P.canopy,!s.frame)
 visible(P.shell,!s.skin)
 visible(P.guide,!s.guide);P.shell.rotation.z=-(s.cell%12)*tick
 P.runner.position.z=3.353-1.096-.38*Math.floor(s.cell/12)
 shine('runner',s.cell===goal?1.46:0)
 visible(P.bud,!s.top)
 for(let k=0;k<8;k++)P['petal'+k].rotation.x=s.petals[k]*(k%2?1.172:1.199)
 P.stem.position.z=2.149+(s.win?.651:0);P.slide.position.z=.04+(s.win?.606:0)
 P.imago.rotation.z=0
 if(!s.win){P.live0.rotation.y=P.live1.rotation.y=0}
 if(!exam){visible(P.foot,true);P.shade.visible=P.ground.visible=true}
 drawItems()
}
// The only text displayed automatically during play is a transient handling tip.
let notice
function whisper(msg,ms=3200){
 let el=$('nudge');clearTimeout(notice)
 el.textContent=msg;el.style.opacity=msg?1:0
 if(msg)notice=setTimeout(()=>el.style.opacity=0,ms)
}
let view,aim,previous
const portrait=()=>innerWidth/innerHeight<1.1
function look(a,h,y,z,size,shift=0,rise=0){
 let x=aim?.a??a
 return {a:x+short(a-x),h,y,z,size,shift,rise,ending:0}
}
function cover(){
 return portrait()?look(.438,.47,2.6,0,15,0,-.385):look(.579,.53,2.49,0,10.04*Math.max(1,1.29*innerHeight/innerWidth),.412,-.012)
}
function fit(a=aim?.a??.554){
 if(s.win)return look(a,.461,2.566,0,5.807)
 if(s.skin)return look(a,.329,2.298,0,4.379)
 if(s.frame)return look(a,.206,2.465,0,4.344)
 if(s.collar)return look(a,.492,2.207,0,s.away.some(Boolean)?11.853:s.doors.some(Boolean)?9.61:7.923)
 return look(a,.515,2.501,0,8.924)
}
function top(z,r=7.763,a=0){aim=look(a,H,z,0,r)}
function side(i){
 focus=i
 aim=look(i*H,.127,2.414,s.doors[i]?1.88:3.05,s.doors[i]?3.774:4.455)
}
function zoomReset(){
 if(down)return
 if(exam)return put()
 if(held)return
 if(!blank)$('clue').hidden=true
 if(bug!==-1){bug=-1;setAssembly();return}
 if(selected){selected='';drawItems();return}
 aim=fit();focus=null
}
function draw(v=view){
 let scale=title&&!portrait()?1:Math.max(1,(portrait()&&tray(s).length?1.187:1.02)*innerHeight/innerWidth)
 if(title&&portrait())scale=Math.max(1,.762*innerHeight/innerWidth)
 if(exam)scale=Math.max(1,.52*innerHeight/innerWidth)
 render({...v,shift:v.shift+(!title&&!exam&&portrait()&&tray(s).length?-.091:0),size:v.size*scale},time,dirty>1)
}
function run(ms,anim,end=()=>{},sound='tick'){
 if(sound)fx(sound)
 clip={ms,anim,end,start:time}
 dirty=3
}
function complete(){
 let c=clip;clip=null;c.anim(1);setAssembly();c.end();dirty=3
}
function change(ms,anim,end,sound){save();run(ms,anim,end,sound)}
function rattle(n,dir='z',d=.039){
 let ob=P[n],init=ob.position[dir]
 run(260,t=>ob.position[dir]=init+d*Math.sin(t*PI*2)*Math.sin(t*PI),nullFn,'fail')
}
function nullFn(){}
function lift(n,d,ms,end=nullFn,axis='z'){
 let o=P[n],base=o.position[axis]
 change(ms,t=>{o.position[axis]=base+d*f(t)**1.56},()=>{o.position[axis]=base;end()},'raise')
}
function update(t){
 let dt=stamp?Math.min(105,t-stamp):16;stamp=t
 if(document.hidden||paused)return
 time+=dt
 if(!title&&!s.win&&!album){s.elapsed+=dt;if(s.elapsed-current>15000){save();current=s.elapsed}}
 if(!title)shore(false,!!s.win)
 if(clip){
  let u=(time-clip.start)/clip.ms
  if(u>=1)complete()
  else clip.anim(u)
  dirty=3
 }
 let moving=false
 for(let k in aim){
  let delta=aim[k]-view[k]
  if(Math.abs(delta)>.00031){view[k]+=delta*(1-Math.exp(-dt*.0096));moving=true;if(k==='a')dirty=3}
  else view[k]=aim[k]
 }
 if(!title&&!exam&&s.win&&!clip&&!album){
  let angle=.394+.371*Math.sin((time-finalAt)*.0045)+.093*Math.sin((time-finalAt)*.009)
  P.live0.rotation.y=angle;P.live1.rotation.y=-angle
  P.imago.rotation.z=.158*Math.sin((time-finalAt)*.0008)
  P.spring.rotation.z=time*.00046
  dirty=3
 }
 if(!title&&!album){
  const hide=!closeView()&&!selected&&bug===-1
  if($('back').hidden!==hide)$('back').hidden=hide
 }
 let busy=moving||!!clip
 if(world.ariaBusy!==String(busy))world.ariaBusy=String(busy)
 if(moving||dirty>0){
  draw()
  dirty=Math.max(0,dirty-1);sceneTime=time
 }else if(!exam&&opts.quality&&time-sceneTime>71){air(time);sceneTime=time}
}
function frame(t){requestAnimationFrame(frame);update(t)}
function unlock(){
 if(!view||!title)return
 title=false;$('title').classList.add('out');$('hud').hidden=false
 P.drum.rotation.z=[0,3,7,13][s.round]*TAU/13
 setAssembly();audio();fx('glass')
 aim=fit(s.frame?0:.479);focus=null
 if(s.crown&&!s.collar)top(4.28)
 if(s.pin&&!s.free){selected='fork';drawItems()}
 if(!ok)whisper('Saving is disabled in this browser.')
}

// Loose components keep the very same geometry from the assembly.
function icon(name){
 let art=name.startsWith('cog')?wheelIcon(+name.at(-1)):name==='fork'?'<circle cx="20" cy="11" r="7"/><circle cx="20" cy="11" r="3" fill="#f9bd56"/><path d="M17 18v32m6 0V18m-8 5h10" stroke-width="2"/>':
 name==='grille'?'<rect x="3" y="15" width="34" height="27" rx="2"/><path d="M11 15v27m9-27v27m9-27v27M3 24h34M3 33h34"/><path fill="currentColor" d="M5 17h13v5H5zm26 0h4v5h-4zM13 26h22v5H13zM5 35h22v5H5z"/>':
 '<path d="M14 9H26V47H14ZM12 12h16m-16 4h16M12 41h16m-16 3h16M18 22v15m4-15v15"/><circle cx="20" cy="17" r="4" fill="'+['#298f8a','#b52c32','#ffdeb8','#8952ab'][+name.at(-1)]+'"/><path d="M14 47h12v3H14zM14 6h12v3H14z" fill="currentColor"/>'+(s.boots[+name.at(-1)]?'<path stroke="#92fad8" stroke-width="2" d="M20 51v4"/>':'')
 return '<svg viewBox="0 0 40 58" aria-hidden="true">'+art+'</svg>'
}
function drawItems(){
 let items=tray(s)
 if(!items.includes(selected))selected=''
 const list=$('items')
 list.replaceChildren()
 for(let n of items){
  let e=document.createElement('button')
  e.id='item'+n;e.className='item'+(selected===n?' active':'')
  e.title=(selected===n?'Inspect':'Select')+' · '+(n==='fork'?'Twin pin':n==='grille'?'Lattice':n[0]==='c'?'Wheel':'Column')
  e.innerHTML=icon(n)
  e.onclick=()=>choose(n)
  e.oncontextmenu=evt=>{evt.preventDefault();choose(n,true)}
  list.append(e)
 }
}
function choose(n,peek=false){
 if(clip||album||paused||down)return
 if(exam){let same=n===exam;put();if(same)return}
 $('clue').hidden=true
 if(n===selected||peek)return inspect(n)
 selected=n;drawItems();fx('tick')
}
function inspect(n){
 whisper('');fx('glass');previous={...aim}
 selected=exam=n
 P.foot.visible=P.shade.visible=P.ground.visible=false
 let post=n.startsWith('post'),o=P[n]
 root.add(o);o.visible=true;o.position.set(0,0,post?1.205:2.52)
 o.rotation.set(post?0:H,0,0,'ZYX')
 aim=post?look(.35,-.422,2.66,0,4.78):look(.36,.26,2.55,0,n==='fork'?2.513:n[0]==='c'?.954:2.684)
 view={...aim}
 $('back').hidden=false
 dirty=3;drawItems()
}
function put(){
 if(clip||!exam)return
 let n=exam;exam=''
 resetItem(n);setAssembly()
 aim=previous;view={...aim}
 $('back').hidden=true;fx('tick')
}
function removeBoot(j){
 let n='boot'+j,o=P[n]
 if(s.boots[j])return
 s.boots[j]=1
 aim=look(.16,-1.04,2.45,0,4.53)
 change(1020,t=>{
  o.rotation.z=-TAU*f(t,0,.67)
  o.position.z=-.24*f(t,0,.67)-4*f(t,.62,1)
  o.position.x=3*f(t,.65,1)
 },()=>{fx('snap');aim=look(0,-1.316,1.233,0,1.624)},'move')
}
function take(n){
 if(n==='fork'){
  s.pin=1
  let o=P.fork
  change(870,t=>{o.position.z=.123+f(t)*3.34;o.position.y=-.98+1.2*f(t);o.rotation.x=-1.33*f(t)},()=>{
   resetItem(n);selected=n;drawItems();fx('glass')
  },'snap')
 }else if(n==='grille'){
  s.grille=1;selected=n
  lift(n,6.4,889,()=>{resetItem(n);selected=n;drawItems();fx('glass')})
 }else{
  let i=+n.at(-1);s.posts[i]=1
  lift(n,8.55,1056,()=>{resetItem(n);inspect(n)})
 }
}
function turnFork(last){
 let key=P.fork,face=last?P.bud:P.lock,depth=last?.115:.188,h=last?3.53:5.263
 if(!s.pin||selected!=='fork'){
  if(!closeView()&&(aim.h<1.34||aim.size>4.3))top(h,last?2.658:3.948)
  else rattle(last?'bud':'lock','z',-.022)
  return
 }
 if(last)s.top=1;else s.free=1
 top(h,last?4.28:5.773)
 selected=''
 let holder=new T.Group()
 face.add(holder);holder.add(key)
 key.rotation.set(H,0,0);key.position.set(0,0,.72);key.visible=true
 change(last?2620:2190,t=>{
  let a=f(t,.23,.53);face.rotation.z=a*(last?TAU:H)
  holder.position.z=depth+1.69*(1-f(t,0,.233)+f(t,.51,.73))
  holder.rotation.x=.47*(1-f(t,0,.2))
  if(!last){let r=f(t,.62,1)*1.436;P.wing0.rotation.y=r;P.wing1.rotation.y=-r}
  else face.position.z=3.46+.11*a+5.14*f(t,.54,1)
  if(t>.72)key.visible=false
 },()=>{
  face.remove(holder);resetItem('fork');fx('glass')
  if(last)aim=look(.375,.647,2.273,0,5.859)
 },'unlock')
}
function bloom(i){
 if(s.bloom.length===4)return
 let b=P['button'+i]
 if(!s.free)return rattle('button'+i,'z',-.041)
 s.bloom.push(i)
 let end=s.bloom.length===4,right=end&&s.bloom.every((j,k)=>order[k]===j),a=b.position.z
 if(end&&!right)s.bloom=[]
 bell([1,0,4,2][i],0,.57)
 change(end?560:265,t=>{
  b.position.z=a-.027*bump(t)
  shine('button'+i,1.31+1.61*bump(t),0xffc462,['amber','ruby'])
  if(end&&!right&&t>.49)for(let k=0;k<4;k++)shine('button'+k,(1-t)*1.71,0xff4422,['amber','ruby'])
 },()=>{if(right){fx('unlock');top(4.873,8.031)}else if(end)fx('fail')},'tick')
}
function dog(j){
 if(s.dogs[j]||s.crown)return
 if(s.bloom.length!==4)return rattle('dog'+j,'z',.025)
 s.dogs[j]=1
 change(427,t=>P['dog'+j].rotation.z=j*H+f(t)*1.8,()=>fx('snap'),'move')
}
function liftCrown(){
 if(!all(s.dogs))return top(5.02)
 s.crown=1
 aim=look(.398,.489,3.05,0,10.86)
 change(2187,t=>{
  P.crown.position.z=4.445+2.62*f(t,0,.58)+5.78*f(t,.63)
  P.crown.position.x=11.9*f(t,.385)
  if(t>.75)top(4.266,7.978)
 },()=>{P.crown.position.set(0,0,4.445);fx('snap')},'raise')
}
function spinTrack(j,n){
 let initial=[...s.rot];s.rot=geared(initial,j,n)
 change(260+69*Math.abs(n),t=>{
  for(let k=0;k<3;k++)P['ring'+k].rotation.z=mix(initial[k],s.rot[k],f(t))*tick
 },nullFn,'tick')
}
function pullBolt(j){
 if(s.bolts[j])return
 let k=s.rot.findIndex((_,k)=>!gap(s.rot,j,k)),d=[.096,.56,1.03,1.902][k<0?3:k]
 if(k<0)s.bolts[j]=1
 change(k<0?646:444,t=>{
  let l=d*(k<0?f(t):f(t,0,.43)-f(t,.49))
  P['bolt'+j].position.set(-l*Math.sin(j*H),l*Math.cos(j*H),0)
  if(k<0)P['pawl'+j].position.z=.156*f(t,.63)
 },()=>fx(k<0?'unlock':'snap'),'move')
}
function removeCollar(){
 if(!all(s.bolts))return rattle('hub')
 s.collar=1
 aim=look(.572,.421,2.416,0,10.38)
 change(2100,t=>{
  P.hub.rotation.z=-TAU*f(t,0,.361)
  P.collar.position.z=4.007+2.12*f(t,.28,.72)+4.75*f(t,.623)
  P.collar.position.x=-10.211*f(t,.49)
 },()=>{P.collar.position.set(0,0,4.007);aim=fit(.573)},'raise')
}
function openDoor(j){
 if(s.doors[j]){side(j);return}
 focus=j;s.doors[j]=1
 aim=look(j*H+.451,.538,2.011,0,9.544)
 change(1512,t=>P['door'+j].rotation.x=H+swing*f(t,.08),()=>{fx('snap');bell(0,.14,.28)},'raise')
}
function keyhole(i){
 let name=selected,j=+name.at(-1)
 if(s.wound[i])return
 if(!name.startsWith('post')||tips[j]!==i||!s.boots[j]){
  if(!closeView())side(i)
  rattle('socket'+i,'z',-.033)
  return
 }
 let pivot=P['socket'+i],key=P[name]
 selected='';s.wound[i]=1
 pivot.add(key);key.position.set(0,0,4);key.rotation.set(0,0,0);key.visible=true
 aim=look(i*H+.51,.371,2.165,2.1,6.107)
 change(1925,t=>{
  key.position.z=.128+4.69*(1-f(t,.04,.325)+f(t,.739,.978))
  pivot.rotation.z=-TAU*f(t,.339,.724)
 },()=>{resetItem(name);fx('unlock');side(i)},'move')
}
function solve(i){
 s.done[i]=1;save();bug=-1
 let h=P['hold'+i]
 run(763,t=>{
  for(let d of [-1,1])P['tenon'+i+'_'+d].position.x=d*(1.226-.179*f(t,0,.68))
  h.position.z=.213+.054*f(t,.43)
 },()=>bell(4,0,.55),'unlock')
}
function collect(j){
 let n='cog'+j,o=P[n]
 if(s.drive)return
 s.gears[j]=-1
 change(674,t=>{
  o.position.z=(o.parent===P['back'+j]?.063:.022)+2.74*f(t,0,.71)
  o.position.x=5.14*f(t,.457)
 },()=>{selected=n;drawItems();fx('glass')},'move')
}
function install(ax){
 if(s.drive)return
 let occupied=s.gears.indexOf(ax)
 if(occupied!==-1)return collect(occupied)
 if(!selected.startsWith('cog'))return closeView()?rattle('stud'+ax):top(3.895,3.545)
 let j=+selected.at(-1),n=selected,o=P[n]
 let can=fits(s.gears,j,ax)
 if(can){s.gears[j]=ax;selected=''}
 P['stud'+ax].add(o);o.visible=true
 let init=o.rotation.z
 change(692,t=>{
  let u=can?f(t):f(t,0,.46)-f(t,.54)
  o.position.set(1.91*(1-u)**3,0,.022+1.319*(1-u))
  o.rotation.z=init+(1-u)*1.53
 },()=>{fx(can?'snap':'fail')},'tick')
}
function drive(){
 if(s.drive)return removeFrame()
 if(!s.gears.every(n=>n>0)){
  let o=P.fixed0
  return run(457,t=>{o.rotation.z=.13*bump(t)},nullFn,'snap')
 }
 s.drive=1
 change(2488,t=>engage(s,f(t)),()=>{fx('unlock');top(3.842,5.153)},'raise')
}
// Clear the canopy on the runners first. The instrument can then be lifted
// above the columns, turned over and lowered into the gap between open staves.
function panelPose(i,t){
 let p=P['panel'+i],a=i*H+.785398*f(t,.53,.84)
 let d=1.573+.814*f(t,.025,.23)+2.133*f(t,.226,.838)
 let z=1.031+3.461*f(t,.235,.524)+(height[i]+.008-4.492)*f(t,.841)
 p.position.set(d*Math.sin(a),-d*Math.cos(a),z)
 p.rotation.set(H+H*f(t,.531,.832),0,a,'ZYX')
}
function remove(i){
 if(s.away[i])return
 let p=P['panel'+i]
 let a=i*H
 aim=look(a+.371,.78,1.77,1.512,10.335);s.away[i]=1
 change(2780,t=>panelPose(i,t),()=>{
  focus=null;aim=look(a+.689,1.085,1.31,4.612,7.931);fx('snap')
 },'raise')
}

function turnSap(i,n){
 if(i===13)return rattle('sap13','z',-.011)
 let v=s.tree[i];s.tree[i]+=n
 change(213,t=>P['sap'+i].rotation.z=-(v+f(t)*n)*H,()=>{
  if(light(s.tree).size===16)solve(0)
 },'tick')
}
function placeBug(i,slot){
 let from=s.bugs[i],to=hook[slot],other=s.bugs.indexOf(to),a=tilt()
 if(other===i){bug=-1;setAssembly();return}
 s.bugs[i]=to;if(other>=0)s.bugs[other]=from
 bug=-1;let b=tilt()
 change(752,t=>{
  let v=f(t,.193,.615),y=f(t,.0,.18)-f(t,.632,.812),rock=f(t,.49,.9)+.058*Math.sin(t*PI*7)*bump(t)
  let dip=P.beam.rotation.z=mix(a,b,rock)
  for(let k=0;k<4;k++){
   let q=P['bug'+k]
   q.rotation.z=-dip
   if(k===i||k===other){
    q.position.x=.319*mix(from,to,k===i?v:1-v)
    q.position.y=(k===i?.168:-.161)*y
    q.position.z=.161+(k===i?.512:.241)*y
   }
  }
 },()=>{fx('snap');if(!torque(s.bugs))solve(1)},'glass')
}
function weigh(i,slot){
 if(bug!==-1)return placeBug(bug,i===null?slot:hook.indexOf(s.bugs[i]))
 if(i===null)return rattle('peg'+slot,'z',.021)
 bug=i;setAssembly();fx('tick')
}
function mount(){
 if(s.grille!==1||selected!=='grille')return side(2)
 s.grille=2;selected=''
 let o=P.grille
 P.panel2.add(o);o.rotation.set(0,0,0);o.visible=true
 side(2)
 change(945,t=>{
  o.position.set(0,1.773+2.892*(1-f(t,0,.47)),.277+2.647*(1-f(t,.46)))
 },()=>{fx('snap');if(s.wound[2]&&matches())solve(2)},'move')
}
const matches=()=>s.dial.every((x,i)=>mod(x,6)===code[i])
function wheel(i,n){
 let v=s.dial[i];s.dial[i]+=n
 change(285,t=>P['dial'+i].rotation.x=-(v+n*f(t))*tick*2,()=>{
  if(matches()&&s.grille===2)solve(2)
 },'tick')
}
function strike(i,t){
 shine('reed'+i,1.97*bump(t)**.54,0xffcc77,['ivory','gold','honey','ruby','azure','iris','fern'])
 P['reed'+i].rotation.x=-.154*bump(t)
}
function perform(){
 if(s.round===3||!s.wound[3])return
 phrase=[];ready=false
 let notes=song[s.round],offset=[0,3,7][s.round],j=-1
 // The parent sets the bearing axis. Only the local spin changes during a phrase.
 let angle=TAU/song.flat().length,start=P.drum.rotation.z,target=offset*angle
 let lead=Math.abs(target-start)>.001?515:0,duration=lead+722*notes.length+331
 run(duration,t=>{
  let ms=duration*t
  if(ms<lead){P.drum.rotation.z=mix(start,target,f(ms/lead));return}
  let v=(ms-lead)/722,k=Math.floor(v),u=v-k
  P.drum.rotation.z=angle*(offset+Math.min(notes.length,v))
  if(k>=notes.length){if(j>=0)strike(notes[j],0);return}
  if(k!==j){if(j>=0)strike(notes[j],0);j=k;bell(notes[k])}
  strike(notes[k],f(u,.0,.844))
 },()=>{ready=true;fx('tick')},'snap')
}
function play(i){
 if(s.round===3)return
 if(!ready)return perform()
 bell(i)
 let right=i===song[s.round][phrase.length]
 run(294,t=>strike(i,t),()=>{
  if(!right){fx('fail');phrase=[];ready=false;return}
  phrase.push(i)
  if(phrase.length===song[s.round].length){
   s.round++;save();phrase=[];ready=false;setAssembly()
   if(s.round===3)solve(3)
   else run(654,nullFn,perform,'glass')
  }
 },'tick')
}
function removeFrame(){
 if(!all(s.away)||!s.drive)return rattle('canopy')
 s.frame=1
 aim=look(.354,.456,2.431,0,7.421)
 lift('canopy',10,2014,()=>{fx('snap');aim=fit(0)})
}
function mazeMove(delta){
 let before=s.cell,next=nextCell(s.cell,delta)
 if(before===goal)return removeGuide()
 if(before===next)return rattle('runner','y',delta===12?-.049:.039)
 let x=P.shell.rotation.z,y=P.runner.position.z
 s.cell=next
 change(317,t=>{
  if(Math.abs(delta)===1)P.shell.rotation.z=x-tick*delta*f(t)
  else P.runner.position.z=y-.38*(delta/12)*f(t)
 },()=>{if(next===goal)fx('unlock')},'move')
}
function removeGuide(){
 s.guide=1
 let o=P.guide
 aim=look(.599,.482,2.17,0,6.201)
 change(1596,t=>{
  o.position.y=-1.359-.637*f(t,0,.41)
  o.position.z=.19+7.12*f(t,.345)
 },()=>{o.position.copy(original.guide.p);fx('snap')},'move')
}
function removeShell(){
 s.skin=1
 aim=look(.414,.284,2.472,0,5.302)
 lift('shell',8.47,2474,()=>{aim=fit(.399);fx('glass')})
}
function petal(i){
 if(s.petals[i])return
 if(!s.top){if(!closeView())top(3.538,3.527);return}
 if(i%2&&(!s.petals[(i+7)%8]||!s.petals[(i+1)%8])){
  let p=P['petal'+i]
  return run(340,t=>p.rotation.x=.042*bump(t),nullFn,'snap')
 }
 s.petals[i]=1
 bell(i%5,0,.49)
 change(959,t=>P['petal'+i].rotation.x=f(t)*(i%2?1.172:1.199),()=>{
  if(all(s.petals))finish()
  else fx('tick')
 },'move')
}
function finish(){
 s.win=1;finalAt=time;aim=look(.364,.527,2.371,0,6.874)
 change(6411,t=>{
  P.stem.position.z=2.149+.651*f(t,.065,.48)
  P.slide.position.z=.04+.606*f(t,.239,.722)
  P.spring.rotation.z=TAU*f(t,0,.735)*3
  P.imago.rotation.z=TAU*f(t,0,.814)
  let v=.41-.371*Math.cos(t*PI*13)
  P.live0.rotation.y=v;P.live1.rotation.y=-v
  if(t>.49)aim=look(-.34,.691,3.843,0,2.269)
 },()=>{
  finalAt=time;$('end').classList.add('open')
  setTimeout(()=>$('end').classList.remove('open'),6900)
 },'final')
}

// Pick directly against the real bevels, including filtered occlusion by other parts.
const ray=new T.Raycaster(),pos=new T.Vector2()
function cast(x,y){
 pos.set(2*x/innerWidth-1,1-2*y/innerHeight)
 ray.setFromCamera(pos,cam)
 let hits=[]
 // Closed layers still cast shadows and appear in the seams. Keep them out of picking.
 function pick(o){
  if(!o.visible||o===P.shade)return
  if(!exam){
   if(o===P.flower&&!s.skin)return
   if(!s.collar&&(o===P.chassis||o===P.canopy))return
   if(o.name.startsWith('panel')&&!s.doors[+o.name.at(-1)])return
  }
  if(o.isMesh)o.raycast(ray,hits)
  else for(let c of o.children)pick(c)
 }
 pick(root)
 if(!hits.length)return null
 let h=hits.reduce((a,b)=>a.distance<=b.distance?a:b)
 let q=root.worldToLocal(h.point.clone())
 let names=[]
 for(let o=h.object.parent;o&&o!==root;o=o.parent)names.push(o.name)
 return {names,x:q.x,y:q.y,z:q.z,p:h.point}
}
function identify(h){
 if(!h)return null
 let g=h.names.find(n=>/^(boot|post|wing|button|clasp|dog|door|ring|bolt|panel|socket|hold|sap|bug|peg|dial|reed|petal|cog|stud|fixed|back|catch)\d+$|^(fork|lock|moth|crown|hub|collar|grille|canopy|drum|music|beam|shell|guide|runner|bud|imago|flower)$/.test(n))
 let [,k,u]=g?.match(/^([a-z]+)(\d*)$/)||[null,'foot','']
 let i=u!==''?+u:null
 let dir=mod(Math.atan2(h.x,-h.y),TAU)
 let side=h.names.find(n=>/^panel\d$/.test(n))
 let face=side?+side.at(-1):round(dir)
 // Let the setting around small sockets, catches and fasteners share their hit area.
 if(!s.crown&&!exam){
  if(k==='post'&&i===0&&!s.pin&&h.z<3.03&&h.z>1.3)k='fork'
  if(h.names.includes('moth')&&Math.hypot(h.x,h.y)<.345)k='lock'
  if(h.names.includes('collar')&&Math.hypot(h.x,h.y)>3.02&&Math.abs(short(dir-face*H))<.107){k='dog';i=face}
 }
 if(s.crown&&!s.collar&&h.names.includes('collar')){
  let d=Math.hypot(h.x,h.y)
  if(d>2.329&&Math.abs(short(dir-face*H))<.094){k='bolt';i=face}
  if(d<.508){k='hub';i=0}
 }
 if(h.names.includes('canopy')&&s.grille>0&&!s.frame&&!s.drive){
  let best=0,min=.351
  for(let j=0;j<6;j++){
   let p=P['stud'+j].position,d=Math.hypot(h.x-p.x,h.y-p.y)
   if(d<min){best=j;min=d}
  }
  if(k!=='cog'&&min<.351){i=best;k=i===0||i===5?'fixed':'stud'}
 }
 if(side&&s.away[face]&&!s.gears[face]&&Math.hypot(h.x-5.881*Math.sin((face+.5)*H),h.y+5.881*Math.cos((face+.5)*H))<.392){k='cog';i=face}
 if(side&&!s.away[face]){
  if(k==='panel'&&h.z<1.642&&Math.abs(Math.cos(face*H)*h.x+Math.sin(face*H)*h.y)<.302){k='socket';i=face}
  if(face===3&&(k==='panel'||k==='drum')&&h.z<2.199&&h.z>1.412){k='music'}
  if(face===0&&k==='panel'&&h.z>1.692&&h.z<3.483){
   let a=Math.round(h.x/.466+1.5),b=Math.round((3.252-h.z)/.463)
   if(a>=0&&a<=3&&b>=0&&b<=3){k='sap';i=a+b*4}
  }
 }
 return {k,i,face,dir,...h}
}
function hit(x,y){
 const h=identify(cast(x,y))
 if(!exam&&s.skin&&s.top&&!s.win&&h?.k==='foot'){
  const a=identify(cast(x-.65,y)),b=identify(cast(x+.65,y))
  if(a?.k==='petal'&&b?.k===a.k&&a.i===b.i)return a
 }
 return h
}

// Only unused space at the very edge can navigate. A working part always wins.
function rim(x,y,turn=true){
 const u=Math.min(44,Math.max(18,innerWidth*.042)),v=Math.min(40,Math.max(18,innerHeight*.055))
 const side=x<u?-1:x>innerWidth-u?1:0
 if(side&&turn&&Math.abs(y-innerHeight*.5)<Math.min(105,innerHeight*.19))return side
 return side||y<v||y>innerHeight-v?2:0
}
function navCursor(edge){
 return edge===2?'zoom-out':edge===1?'e-resize':edge===-1?'w-resize':'grab'
}

function closeView(){
 return !!exam||aim.size<fit().size*.91||aim.z>1.2||aim.h>1.32
}
function cameraEdge(x,y){
 return closeView()?rim(x,y,!exam&&!(s.frame&&!s.skin)):0
}
function navigate(x,y){
 const edge=cameraEdge(x,y)
 if(edge===2)return zoomReset()
 if(edge){
  if(aim.h>1.27)aim.a=(Math.round(aim.a/H)+edge)*H
  else side(mod(Math.round(aim.a/H)+edge,4))
 }
}
function tap(h,dx=0,dy=0,n=1,x=innerWidth/2,y=innerHeight/2){
 const close=closeView()
 const nav=()=>navigate(x,y)
 if(!h)return nav()
 let {k,i,face,names,z}=h,drag=Math.abs(dx)+Math.abs(dy)>6
 if(exam){
  if(k==='boot'||(exam.startsWith('post')&&z<1.324))removeBoot(+exam.at(-1))
  else if(!drag&&cameraEdge(x,y))nav()
  return
 }
 if(album)return
 if(s.win){
  if(k==='imago'||k==='flower')aim=look(aim.a,.617,3.812,0,2.337)
  else nav()
  return
 }
 if(!s.crown){
  if(k==='fork'&&!s.pin)return take('fork')
  if(k==='dog'||k==='clasp')return dog(i)
  if(names.includes('crown')){
   if(all(s.dogs))return liftCrown()
   if(!s.free&&(k==='lock'||(names.includes('moth')&&selected==='fork')))return turnFork(false)
   if(close)return nav()
   top(s.free?4.936:5.073,s.free&&s.bloom.length<4?5.982:7.78)
   return
  }
  if(k==='button')return bloom(i)
  if(k==='post'||k==='boot'){
   if(close)return nav()
   aim=look(i*H+H/2,.098,2.472,3.011,4.387);return
  }
  if(k==='door'||k==='collar')return close?nav():side(face)
 }
 if(s.crown&&!s.collar){
  if(k==='bolt')return pullBolt(i)
  if(k==='ring')return spinTrack(i,n)
  if(k==='hub')return removeCollar()
  if(k==='collar'&&all(s.bolts))return removeCollar()
  if(close)return nav()
  top(4.268,8.122);return
 }
 if(s.collar&&!s.frame){
  if(k==='cog'&&!s.drive)return collect(i)
  if(k==='stud'&&!s.drive)return install(i)
  if(k==='fixed')return drive()
  if(names.includes('panel'+face)&&s.away[face]){
   if(close)return nav()
   aim=look(face*H+H/2,1.459,height[face],5.882,3.729);focus=null;return
  }
  if(k==='post'||k==='boot')return take('post'+i)
  if(names.some(n=>/^door\d$/.test(n))){
   let d=+names.find(n=>/^door\d$/.test(n)).at(-1)
   if(!s.doors[d])return openDoor(d)
   if(close)return nav()
   aim=look(d*H,1.362,1.31,4.44,4.302);focus=d;return
  }
  if(k==='grille'&&s.grille===0)return take('grille')
  if(k==='canopy'||k==='catch'||k==='stud'||k==='cog'){if(s.drive)return removeFrame();if(close)return nav();top(3.96,s.grille?3.916:5.27);return}
  if(names.includes('panel'+face)){
   focus=face
   if(s.done[face])return remove(face)
   if(face===2&&s.grille===1&&selected==='grille'&&k!=='socket')return mount()
   if(!s.wound[face]){
    if(k==='socket'||selected.startsWith('post'))return keyhole(face)
    if(close)return nav()
    side(face);rattle('socket'+face,'z',.047);return
   }
   if(k==='sap')return turnSap(i,n)
   if(k==='peg')return weigh(null,i)
   if(k==='bug')return weigh(i)
   if(k==='dial')return wheel(i,n)
   if(k==='music'||k==='drum')return perform()
   if(k==='reed')return play(i)
   if(face===2&&k==='panel'&&s.grille===0&&aim.size<4.65)return rattle('panel2','y',-.018)
   return close?nav():side(face)
  }
  if(k==='shell'||k==='guide'||k==='runner'){
   if(s.drive)return removeFrame()
   if(all(s.away))return close?nav():top(3.915,4.099)
   return rattle('canopy')
  }
 }
 if(s.frame&&!s.skin){
  if(s.guide)return removeShell()
  if(s.cell===goal)return removeGuide()
  if(!names.includes('shell')&&!names.includes('guide'))return nav()
  if(Math.abs(short(aim.a))>.99&&!drag)return nav()
  if(drag)return mazeMove(Math.abs(dy)>Math.abs(dx)?Math.sign(dy)*12:-Math.sign(dx))
  let z0=3.353-.38*Math.floor(s.cell/12),dz=h.z-z0
  if(k==='runner'||(Math.abs(h.x)<.21&&-h.y>1.02&&Math.abs(dz)<.199)){
   let v=neighbors(s.cell)
   if(v.includes(s.cell+12))return mazeMove(12)
   if(v.includes(s.cell-12))return mazeMove(-12)
   return rattle('runner','y',.05)
  }
  if(Math.abs(h.x)<.288)return mazeMove(dz>0?-12:12)
  return mazeMove(h.x>0?1:-1)
 }
 if(s.skin){
  if(k==='bud'||(!s.top&&selected==='fork'&&h.z>3.07))return turnFork(true)
  if(k==='petal')return petal(i)
  return nav()
 }
 return nav()
}
let down=null,touches=new Map(),pinch=null,hoverAt=0
const blocked=()=>title||paused||!!clip||!!album
const span=()=>{let [a,b]=[...touches.values()];return Math.hypot(a.x-b.x,a.y-b.y)}
function zoom(r,x,y){
 if(!exam&&aim.size>5.5&&r<1){
  let h=hit(x,y)
  if(h){
   if(h.names.includes('crown')||s.crown&&!s.collar&&h.names.includes('collar')){
    if(aim.h>.598||h.z>4.962){aim.y=mix(aim.y,h.z,.337);aim.h=mix(aim.h,H,.311);aim.z*=.7}
   }else if(aim.h<1.215){
    let depth=h.x*Math.sin(aim.a)-h.y*Math.cos(aim.a)
    aim.y=mix(aim.y,clamp(h.z,1.531,3.58),.27)
    aim.z=mix(aim.z,clamp(depth,0,3),.24)
   }
  }
 }
 let size=clamp(aim.size*r,exam?1.215:1.827,exam?6.98:16.54)
 if(!exam){
  if(size>aim.size){let w=clamp((size-4.5)/4.561,0,1);aim.z*=1-w;aim.y=mix(aim.y,fit().y,w)}
  let d=.966
  aim.shift=clamp(aim.shift*r**-1+2*(.5-x/innerWidth)*(1/r-1)*d,-1.3,1.3)
  aim.rise=clamp(aim.rise*r**-1+2*(y/innerHeight-.5)*(1/r-1)*d,-1.4,1.4)
  if(size>9){aim.shift=aim.rise=0}
 }
 aim.size=size
}
world.onwheel=e=>{e.preventDefault();if(!blocked())zoom(Math.exp(clamp(e.deltaY,-188,188)*.00154),e.clientX,e.clientY)}
world.oncontextmenu=e=>e.preventDefault()
world.onpointerdown=e=>{
 if(blocked())return
 let x=e.clientX,y=e.clientY
 if(e.button===2){zoomReset();return}
 if(e.button!==0)return
 if(!blank)$('clue').hidden=true
 world.setPointerCapture(e.pointerId);touches.set(e.pointerId,{x,y})
 if(touches.size>=2){if(down?.part){if(down.pose!==undefined)dragPose(down,0,0);setAssembly()}pinch=span();down=null;return}
 down={x,y,id:e.pointerId,h:hit(x,y),start:{...aim},drag:false,part:false}
}
function canDrag(h,dx,dy){
 if(!h||exam)return false
 let {k,i,face}=h
 if(s.frame&&!s.skin&&k==='guide'&&s.guide)return false
 if(!s.crown)return k==='fork'||s.bloom.length===4&&k==='dog'||all(s.dogs)&&k==='crown'&&dy<0
 if(!s.collar)return k==='ring'||k==='bolt'||k==='hub'
 if(!s.frame){
  if(k==='post'&&dy<0||k==='door'&&!s.doors[i]&&dy>0||k==='grille'&&!s.grille&&dy<0)return true
  return k==='hold'&&s.done[face]||k==='bug'&&s.wound[1]||k==='dial'&&s.wound[2]
 }
 if(!s.skin)return (k==='shell'||k==='runner'||k==='guide')&&Math.abs(short(aim.a))<1.35
 return !s.win&&k==='petal'&&s.top&&!s.petals[i]
}
world.onpointermove=e=>{
 if(blocked())return
 let x=e.clientX,y=e.clientY
 if(touches.has(e.pointerId))touches.set(e.pointerId,{x,y})
 if(pinch&&touches.size>=2){
  let d=span();if(d>10)zoom(pinch/d,innerWidth/2,innerHeight/2);pinch=d;return
 }
 if(!down){
  if(performance.now()-hoverAt>72&&e.pointerType==='mouse'){
   hoverAt=performance.now();let k=hit(x,y)?.k
   const active=exam?k==='boot':k&&!['foot','door','crown','canopy','panel','collar','post','wing','moth','back'].includes(k)||k==='post'&&s.collar||k==='door'&&s.collar
   world.style.cursor=active?'pointer':navCursor(cameraEdge(x,y))
  }
  return
 }
 let {x:x0,y:y0,h,start:a}=down,dx=x-x0,dy=y-y0
 if(!down.drag&&Math.hypot(dx,dy)>6){
  const part=canDrag(h,dx,dy)
  if(!part&&closeView()&&Math.hypot(dx,dy)<(e.pointerType==='touch'?16:11))return
  down.drag=true;down.part=part
 }
 if(!down.drag)return
 if(!down.part){
  let scale=Math.min(innerWidth,innerHeight)
  aim.a=a.a-dx*4.65/scale
  aim.h=clamp(a.h+dy*3.235/scale,exam?-H:.018,H)
  if(!exam){
   let p=clamp((aim.h-.57)/.713,0,1)
   if(a.z>0)aim.z=a.z*(1-p)
   if(aim.size>5.7&&aim.h>.904)aim.y=mix(a.y,s.crown?(s.collar?2.845:4.278):4.77,p)
   if(a.h>1.056&&aim.h<1.025){aim.y=mix(2.485,a.y,p);aim.z=(1-p)*(a.size<5.35?(s.collar?1.685:2.964):0)}
   aim.shift=aim.rise=0
  }
  focus=null
 }else if(h.k==='ring'){
  const c=new V(0,0,4.265);root.localToWorld(c);c.project(cam)
  let cx=(c.x+1)*innerWidth/2,cy=(1-c.y)*innerHeight/2
  let diff=short(Math.atan2(cy-y,x-cx)-Math.atan2(cy-y0,x0-cx))
  down.turn=diff/tick
  for(let k=0;k<3;k++)P['ring'+k].rotation.z=geared(s.rot,h.i,down.turn)[k]*tick
  dirty=3
 }else if(h.k==='bug'){
  let p=P['bug'+h.i];p.position.z=.647
  p.position.x=clamp(s.bugs[h.i]*.319+dx*aim.size/innerHeight,-1.012,1.012)
  dirty=3
 }else dragPose(down,dx,dy)
}
function cancelPointer(e){
 touches.delete(e.pointerId);if(touches.size<2)pinch=null
 if(down?.part){if(down.pose!==undefined)dragPose(down,0,0);setAssembly()}
 down=null
}
world.onpointercancel=cancelPointer
world.onpointerup=e=>{
 touches.delete(e.pointerId);if(touches.size<2)pinch=null
 if(!down||blocked()){down=null;return}
 let {x,y,h,drag,part,turn,pose}=down
 if(pose!==undefined)dragPose(down,0,0)
 down=null
 if(!drag)return tap(h,0,0,1,x,y)
 if(!part)return
 let dx=e.clientX-x,dy=e.clientY-y
 if(h.k==='ring'&&turn!=null){
  let a=geared(s.rot,h.i,turn),b=geared(s.rot,h.i,Math.round(turn))
  s.rot=b
  return change(173,t=>{for(let k=0;k<3;k++)P['ring'+k].rotation.z=mix(a[k],b[k],f(t))*tick},nullFn,'tick')
 }
 if(h.k==='bug'){
  let q=P['bug'+h.i].position.x
  let slot=hook.reduce((a,b)=>Math.abs(q-b*.319)<Math.abs(q-a*.319)?b:a)
  return placeBug(h.i,hook.indexOf(slot))
 }
 tap(h,dx,dy,h.k==='dial'&&dy<0?-1:1)
 if(clip&&pose>0){clip.start=time-clip.ms*pose;clip.anim(pose)}
}

let hints=[],index=0
function hint(){
 if(album||title||paused)return
 if(!$('clue').hidden){$('clue').hidden=true;return}
 blank=false;$('hud').hidden=false
 hints=advice(s,exam,selected,focus??round(aim.a),ready)
 index=0;showHint()
}
function showHint(){
 $('words').textContent=hints[index];$('clue').hidden=false;$('more').hidden=index>=hints.length-1
}
$('more').onclick=()=>{index++;showHint()}
$('ask').onclick=hint;$('dismiss').onclick=()=>$('clue').hidden=true
$('start').onclick=unlock;$('back').onclick=()=>{if(!blocked())zoomReset()}
function sheet(name){
 for(let n of ['prefs','controls','erase'])$(n).hidden=name!==n
}
function pause(){
 if(title)return
 if(album)return endAlbum()
 paused=!paused
 if(down)cancelPointer({pointerId:down.id})
 $('menu').hidden=!paused;sheet('prefs')
 $('gallery').hidden=!s.win||!!clip;$('full').textContent=document.fullscreenElement?'Exit':'Enter'
 $('saved').textContent=ok?'Progress saves automatically.':'Storage is unavailable.'
 if(paused)save()
 audioVisibility(paused)
}
$('pause').onclick=$('resume').onclick=pause
$('tutorial').onclick=()=>sheet('controls')
$('return').onclick=$('cancel').onclick=()=>sheet('prefs')
$('reset').onclick=()=>sheet('erase')
$('restart').onclick=()=>{s=fresh();save();location.reload()}
$('quality').onclick=()=>{prefs.quality=(prefs.quality+1)%3;configure();resize()}
$('full').onclick=async()=>{
 try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen()}catch{}
 $('full').textContent=document.fullscreenElement?'Exit':'Enter'
}
for(let n of ['sound','amb','ex']){
 $(n).oninput=e=>{prefs[n]=+e.target.value;configure()}
 $(n).value=prefs[n]
}
document.addEventListener('visibilitychange',()=>{if(!title)save();audioVisibility(paused||document.hidden)})
addEventListener('pagehide',()=>{if(!title)save()})
addEventListener('keydown',e=>{
 if(e.altKey||e.ctrlKey||e.metaKey)return
 let k=e.key.toLowerCase()
 if(title){if(k==='enter'||k===' '){e.preventDefault();unlock()}return}
 if(k==='escape'){
  if(!$('clue').hidden){$('clue').hidden=true;return}
  if(!paused&&exam&&!clip)return put()
  if(blank) {blank=false;$('hud').hidden=false;return}
  return pause()
 }
 if(k==='f'&&!paused&&!album){blank=!blank;$('hud').hidden=blank;return}
 if(blocked())return
 if(k==='h'||k==='?')hint()
 if(k===' '||k==='backspace'){e.preventDefault();zoomReset()}
 if(k==='='||k==='+')zoom(.81,innerWidth/2,innerHeight/2)
 if(k==='-')zoom(1.24,innerWidth/2,innerHeight/2)
 let d={arrowleft:-1,arrowright:1,arrowup:-12,arrowdown:12}[k]
 if(!d)return
 e.preventDefault()
 if(s.frame&&!s.guide&&!exam)return mazeMove(d)
 if(Math.abs(d)===1)aim.a=exam?aim.a+d*H/2:(Math.round(aim.a/H)+d)*H
 else aim.h=clamp(aim.h-d*.031,exam?-H:.02,H)
})
// Optional, silent reconstruction after the final bow
let restored
function endAlbum(){
 if(!album)return
 album=false;clip=null
 s=restored;zeroPoses()
 $('hud').hidden=blank;setAssembly();aim=fit(.524)
}
function zeroPoses(){
 for(let [n,a] of Object.entries(original)){
  if(['table','shade','ground'].includes(n))continue
  let o=P[n]
  o.position.copy(a.p);o.rotation.copy(a.r)
 }
}
$('gallery').onclick=()=>{
 pause();album=true;restored=s
 s=fresh();zeroPoses();setAssembly()
 $('hud').hidden=true
 view=aim=look(.53,.321,2.57,0,9.189)
 aim={...view}
 run(19161,t=>{
  let w=f(t,.049,.433)-f(t,.61,.974),a=.512+TAU*f(t),d=3.102*w
  for(let i=0;i<4;i++){
   let b=H*i
   P['dog'+i].rotation.z=b+1.8*f(w,0,.086)
   P['door'+i].rotation.x=H+swing*f(w,.327,.71)
   P['post'+i].position.z=.965+4.61*f(w,.44,1)
   // Withdraw the catches and clear the roof rebate before raising the panel.
   for(let side of [-1,1])P['tenon'+i+'_'+side].position.x=side*(1.226-.179*f(w,.355,.478))
   let radius=1.573+.676*f(w,.48,.635)+2.424*f(w,.692,1)
   P['panel'+i].position.set(radius*Math.sin(b),-radius*Math.cos(b),1.031+1.038*f(w,.627,.779))
  }
  P.crown.position.z=4.445+7.6*f(w,.084,.94)
  P.collar.position.z=4.007+5.627*f(w,.14,1)
  P.canopy.position.z=3.66*f(w,.541,1)
  view={a,h:.351-.151*w,y:2.57+3.966*w,z:0,size:8.867+6.331*w,shift:0,rise:0,ending:0};aim={...view}
 },endAlbum,'move')
}
async function begin(){
 configure(false)
 await init()
 for(let [k,o] of Object.entries(P))original[k]={p:o.position.clone(),r:o.rotation.clone(),parent:o.parent}
 let real=s;s=fresh();setAssembly();s=real
 if(played)$('start').textContent='Continue'
 if(matchMedia('(pointer:coarse)').matches)$('intro').textContent='Drag to turn   ·   Pinch to zoom   ·   Tap to touch'
 view=cover();aim={...view}
 draw()
 addEventListener('resize',()=>{resize();if(title){view=cover();aim={...view}}dirty=3})
 $('veil').style.opacity=0;setTimeout(()=>$('veil').hidden=true,1220)
 requestAnimationFrame(frame)
 if(DEBUG){
  window.test={
   T,P,cam,root,hit,tap,side,top,fit,choose,inspect,put,mazeMove,view:()=>view,aim:()=>aim,s:()=>s,exam:()=>exam,selected:()=>selected,info:()=>({clip:!!clip,ready,paused,focus,bug,title,exam,selected}),
   sample:t=>{if(!clip)throw Error('No motion');clip.anim(t);scene.updateMatrixWorld()},
   see:v=>{Object.assign(aim,v);view={...aim};dirty=3;draw()},
   load:r=>{if(exam)put();if(title)unlock();s=Object.assign(fresh(),r);clip=null;selected='';phrase=[];ready=false;P.drum.rotation.z=[0,3,7,13][s.round]*TAU/13;setAssembly();view=fit(0);aim={...view};draw()},
   settle:(paint=true)=>{let i=0;while(clip&&i++<20)complete();view={...aim};scene.updateMatrixWorld();if(paint)draw()},
   p:(n,x=0,y=0,z=0)=>{let a=P[n].localToWorld(new V(x,y,z)).project(cam);return [(a.x+1)*.5*innerWidth,(1-a.y)*.5*innerHeight]}
  }
 }
}
begin().catch(e=>{console.error(e);$('status').textContent='Could not light the room. Open in Edge or Chrome with WebGL 2 enabled.'})


// Direct manipulation only previews a pose. Releasing past the detent commits it.
// This keeps a save made during a long drag in a fully stable mechanical state.
function dragPose(d,dx,dy){
 const {k,i,face}=d.h
 const distance=Math.hypot(dx,dy)/Math.min(innerWidth,innerHeight)
 let t=clamp(distance*3.17,0,.93),n=dy<0?-1:1
 const scale=aim.size*Math.max(1,innerHeight/innerWidth)
 let unit=scale/innerHeight
 if(k==='dog'&&!s.dogs[i]){
  t=clamp(Math.hypot(dx,dy)*unit/.894,0,.934)
  P['dog'+i].rotation.z=i*H+1.8*f(t)
 }else if(k==='fork'&&!s.pin){
  t=clamp(Math.hypot(dx,dy)*unit*.37,0,.529)
  P.fork.position.z=.123+f(t)*3.34;P.fork.position.y=-.98+1.2*f(t);P.fork.rotation.x=-1.33*f(t)
 }else if(k==='post'&&!s.posts[i]){
  t=Math.pow(clamp(-dy*unit/10.3,0,.335),.51)
  P['post'+i].position.z=.965+8.55*f(t)**1.56
 }else if(k==='crown'&&all(s.dogs)){
  t=clamp(-dy*unit/5.96,0,.371)
  P.crown.position.z=4.445+2.62*f(t,0,.58)
 }else if(k==='door'&&!s.doors[i]){
  t=clamp(dy*unit/3.72,0,.919)
  P['door'+i].rotation.x=H+swing*f(t,.08)
 }else if(k==='dial'&&!s.done[2]){
  t=clamp(Math.abs(dy)*unit/.381,0,.95)
  P['dial'+i].rotation.x=-(s.dial[i]+n*f(t))*tick*2
 }else if(k==='bolt'&&!s.bolts[i]){
  let stop=s.rot.findIndex((_,k)=>!gap(s.rot,i,k))
  if(stop>=0)return
  t=clamp(Math.hypot(dx,dy)*unit/1.963,0,.957)
  let l=1.902*f(t)
  P['bolt'+i].position.set(-l*Math.sin(i*H),l*Math.cos(i*H),0)
  P['pawl'+i].position.z=.156*f(t,.63)
 }else if(k==='petal'&&(!i||i%2===0||s.petals[(i+7)%8]&&s.petals[(i+1)%8])){
  P['petal'+i].rotation.x=f(t)*(i%2?1.172:1.199)
 }else if(k==='hold'&&!s.away[face]){
  t=clamp(distance*1.71,0,.363)
  panelPose(face,t)
 }else if(['runner','shell','guide'].includes(k)&&!s.guide&&s.cell!==goal){
  let delta=Math.abs(dy)>Math.abs(dx)?n*12:-Math.sign(dx),x=s.cell
  let can=delta!==0&&nextCell(x,delta)!==x
  t=clamp(Math.hypot(dx,dy)*unit/(Math.abs(delta)>1?.498:.759),0,can?.914:.131)
  P.shell.rotation.z=-(x%12)*tick-(Math.abs(delta)===1?delta*f(t)*tick:0)
  P.runner.position.z=3.353-1.096-Math.floor(x/12)*.38-(Math.abs(delta)>1?.38*delta/12*f(t):0)
  if(!can)t=0
 }else return
 if(t>.3&&!d.tick){fx('tick');d.tick=true}
 dirty=3;d.pose=t
}

