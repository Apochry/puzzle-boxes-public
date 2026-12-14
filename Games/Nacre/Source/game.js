import {T,P,$,cam,init,render,resize,air,pointerLight,opts,lens,clamp,mod,mix,TAU} from './engine'
import {fx,audio,bell,levels,shore,audioVisibility} from './sound'
import {pose,song,tile,smooth} from './mechanism'
import * as R from './logic.mjs'
import {shot,finder,spin,blend,targets,hit,identify,side,project,coord,aspect} from './views'
import * as Bench from './bench'
import {guide} from './guide'
const Q=Math.PI/2,clock=()=>performance.now(),main=$('world')
let s=R.begin(),view,focus='title',intro=true,paused=false,hidden=false,active='',look=null,op=null,dirty=true,paint=true,pen=null,tips=0,hold=0,last=0,now=0,canSave=true,saved,toast,after,ending=0
let prefs={sound:61,amb:48,ex:62,quality:1}
const read=k=>{try{return JSON.parse(localStorage.getItem('nacreMoonrise.'+k))}catch{return null}}
function write(k,v){try{localStorage.setItem('nacreMoonrise.'+k,JSON.stringify(v))}catch{canSave=false}}
let lastMark=''
function save(){write('session',s)}
function bookmark(){
 if(!canSave||ending||intro||op||look||paused||held||pen||pointers.size)return
 // Match the exact mechanical position so an interrupted movement can never restore a stale view.
 let snap={position:JSON.stringify(s),focus,active,aspect:aspect(),view:{a:view.a,h:view.h,x:view.x,y:view.y,z:view.z,size:view.size,shift:0,rise:0}}
 let key=JSON.stringify(snap)
 if(lastMark!==key){write('view',snap);lastMark=key}
}
const inv={
 loupe:['Polarising glass','<circle cx="20" cy="19" r="12" fill="#088991"/><circle cx="20" cy="19" r="9"/><path d="M29 28l12 12-3 3-12-12M14 18q0-5 6-5" stroke-width="2"/>'],
 key:['Winding key','<path d="M16 34L32 14" stroke-width="7"/><path d="M16 34L32 14" stroke="#0b1e30" stroke-width="3"/><circle cx="16" cy="34" r="6" fill="#ae7533"/><circle cx="32" cy="14" r="6" fill="#ae7533"/><rect x="13.5" y="31.5" width="5" height="5" fill="#301b1b"/><circle cx="32" cy="14" r="4" fill="#883320"/>'],
 boat:['Red junk','<path d="M7 31q16 5 34-1l-6 9H14z" fill="#a34121"/><path d="M22 31V6M32 31V12M9 28L12 13L22 8V26ZM25 27V15L34 12L38 25Z" fill="#c3301a"/><path d="M12 18L22 14M11 23L22 20M25 21L36 18"/>']
}
let held='',hand=null
function showItem(id=''){
 if(op||intro||paused||pen||!!id===!!held)return
 reflect()
 clearTimeout(hold);hush();held=id
 Bench.inspect(id)
 hand=null;pointers.clear()
 $('hud').classList.toggle('bench',!!id)
 $('caption').textContent=id?inv[id][0]:''
 $('caption').hidden=!id
 if(id){lens.z=0;$('glass').hidden=true;fx('glass');main.style.cursor='grab'}
 else {
  $('glass').hidden=active!=='loupe'
  magnify(innerWidth*.5,innerHeight*.5)
  fx('tick')
 }
 dirty=true;inventory()
}
function inventory(){
 let root=$('items');root.innerHTML=''
 for(let [id,[label,icon]] of Object.entries(inv)){
  if(!s[id]||id==='key'&&s.drive||id==='boat'&&s.harbor>=0)continue
  let e=document.createElement('button')
  e.title=label;e.setAttribute('aria-label',label);e.setAttribute('aria-pressed',active===id)
  e.className='item'+(active===id?' active':'')
  e.innerHTML='<svg viewBox="0 0 48 48">'+icon+'</svg>'
  e.oncontextmenu=ev=>ev.preventDefault()
  e.onpointerdown=ev=>{
   if(ev.button!==0||op||paused||pen||held)return
   e.setPointerCapture(ev.pointerId)
   clearTimeout(hold);hold=setTimeout(()=>showItem(id),475)
  }
  e.onpointerup=e.onlostpointercapture=e.onpointercancel=()=>clearTimeout(hold)
  e.onclick=ev=>{if(op||held)return;if(ev.shiftKey)return showItem(id);audio();select(active===id?'':id);fx(id==='loupe'?'glass':'tick')}
  root.append(e)
 }
 $('back').hidden=(!held&&!active&&focus==='free'&&!closeView())||intro
 $('hud').hidden=intro||hidden||paused||!!ending
}
function reflect(a){
 let part=''
 if(a&&!intro&&!held&&!op&&!look&&!paused){
  part=({sail:'junk',get:a.i?'winder':'loupe',reed:'reed17',undo:'reverse',lift:'platform',crescent:'',dot:'',return:''})[a.name]??a.o
 }
 if(pointerLight(part))paint=true
}
main.onpointerleave=()=>reflect()
function select(name){
 reflect()
 active=name
 $('glass').hidden=active!=='loupe'||paused||intro
 if(active==='loupe')magnify(innerWidth/2,innerHeight/2)
 else {lens.z=0;paint=true}
 inventory()
}
function magnify(x,y){
 if(active!=='loupe'||paused)return
 let d=Math.min(innerWidth,innerHeight)*.365
 lens.set(x/innerWidth,1-y/innerHeight,d*.5/innerHeight)
 Object.assign($('glass').style,{left:x+'px',top:y+'px',width:d+'px',height:d+'px'})
 paint=true
}
function message(str){
 clearTimeout(toast);$('nudge').textContent=str;$('nudge').style.opacity=1
 toast=setTimeout(()=>$('nudge').style.opacity=0,1700)
}
function hush(){tips=0;$('clue').hidden=true;$('nudge').style.opacity=0}
function hint(more=false){
 if(held||intro||paused||op)return
 hidden=false;inventory()
 if(!more&&tips){hush();return}
 let [list,target]=guide(s,focus,active)
 tips=more?Math.min(list.length,tips+1):1
 $('clue').hidden=false;$('words').textContent=list[tips-1];$('more').hidden=tips>=list.length
 if(target&&tips===list.length&&focus!==target)aim(target)
}
function aim(name,time,angle){
 stopFilm()
 reflect()
 let to=shot(name,s,angle)
 if(time===undefined)time=clamp(433+200*Math.abs(spin(view.a,to.a))+150*Math.abs(to.h-view.h),480,1160)
 focus=name;look={from:{...view},to,time,start:clock()}
 if(time===0){view=to;look=null}
 inventory();dirty=true
}
function back(){
 if(op||intro||paused)return
 if(held)return showItem()
 if(tips){hush();return}
 if(ending){stopFilm();return}
 if(focus==='atlas'&&R.spread(s)){select('');aim('lower');return}
 if(active){select('');fx('tick');return}
 if(focus==='river')aim('right')
 else if(focus==='crane')aim('left')
 else aim('free',650,view.a)
}
function begin(){
 if(!intro)return
 audio();fx('glass');intro=false;$('title').classList.add('out');setTimeout(()=>$('title').hidden=true,610)
 const m=read('view'),q=m?.view
 if(m?.position===JSON.stringify(s)&&q&&Number.isFinite(q.a)&&[q.h,q.x,q.y,q.z,q.size].every(Number.isFinite)&&q.size>0){
  aim(m.focus,955,q.a)
  if(Math.abs(m.aspect-aspect())<.02)look.to=q
  if(m.active&&s[m.active])select(m.active)
 }else aim(resumeView(),955)
 inventory();save()
}
function resumeView(){
 if(R.stage(s)==='sight')return 'sight'
 if(R.stage(s)==='tide'&&JSON.stringify(s.tide)!==JSON.stringify(R.begin().tide))return 'tide'
 if(R.stage(s)==='carp'&&s.dots.some(Boolean))return 'rear'
 if(s.drawer)return 'tools'
 if(R.over(s))return 'end'
 if(R.spread(s))return s.shutter?side(s.drive):'lower'
 if(s.lid===1)return 'map'
 if(s.drive)return side(s.drive)
 if(R.traced(s)&&!R.escaped(s))return 'bolt'
 return 'free'
}
// Changes are committed as complete detents. Leaving during a movement cannot save a halfway collision.
function change(data,span=315,sound='tick',done=null,before=null){
 reflect()
 let prev=before||s
 s={...s,...data};save();hush()
 if(sound)fx(sound)
 op={prev,span,start:clock(),done}
 dirty=true
 if(!span)complete()
}
function complete(){
 let x=op;op=null;pose(s,s,1,now);dirty=true;inventory();if(x?.done)x.done()
}
function dull(){fx('fail')}
function ring(i,n){
 let q=s.ring.slice();q[i]+=n
 change({ring:q},220+66*Math.abs(n),'snap',()=>{
  if(R.painted(s)){fx('unlock');aim('left',652)}
 })
}
function fish(i){
 let q=R.swim(s.shoal,i)
 if(q<0){dull();return}
 change({shoal:R.next(s.shoal,i,q),undo:[...s.undo,s.shoal]},344,'move',()=>{
  if(R.crossed(s)){fx('unlock');aim('right',652)}
  else if(!s.shoal.some((_,j)=>R.swim(s.shoal,j)>=0))tintUndo()
  else bell(i%5,0,.24)
 })
}
function tintUndo(){fx('fail')}
function undo(){
 if(!s.undo.length)return dull()
 change({shoal:s.undo.at(-1),undo:s.undo.slice(0,-1)},323,'snap')
}
function rail(i,steps){
 let q=R.bar(s.tide,i,steps)
 if(q[i]===s.tide[i])return dull()
 change({tide:q},210+73*Math.abs(q[i]-s.tide[i]),'move',()=>{
  if(q[s.ship]===q[s.ship+1])bell(q[i],0,.4)
 })
}
function sail(dir=1){
 if(R.dock(s)){
  if(s.drawer)return aim('tools')
  select('')
  change({boat:true},606,'glass',()=>{if(s.lid)aim('map',1097)})
  return
 }
 let j=s.ship+dir
 if(s.tide[j]!==s.tide[s.ship])return dull()
 change({ship:j},479,'wave',()=>{
  bell(j%5,0,.46)
  if(R.dock(s)){fx('unlock');aim('tide',538)}
 })
}
function drawer(){
 if(!R.dock(s))return dull()
 let open=!s.drawer;select('')
 aim(open?'tools':'tide',734)
 change({drawer:open},858,'move',()=>fx('snap'))
}
function acquire(i){
 let key=i?'key':'loupe'
 change({[key]:true},569,'glass',()=>{
  if(s.key&&s.loupe){fx('snap');if(!s.drive){aim('free',977,.468);change({drawer:false},727,'move')}}
 })
}
function lace(n){
 if(!s.loupe)return dull()
 let j=n>=10?1:0,i=n%10,k=s.dots[j],total=6+j
 if(k===total)return bell(4,0,.4)
 if(active!=='loupe'&&k===0)return dull()
 let q=i===k?k+1:i===k-1?k-1:i===0?1:0
 let d=R.next(s.dots,j,q)
 if(i===k)bell((i+2*j)%5,0,.65)
 if(R.traced({dots:d})){
  select('')
  change({dots:d},1416,'unlock',()=>aim('bolt',675))
 }else change({dots:d},182,i===k?'tick':'fail')
}
function block(i,steps){
 let [lo,hi]=R.reach(s.blocks,i),v=s.blocks[i]
 let k=steps===undefined?(hi!==v?hi:lo):clamp(v+steps,lo,hi)
 if(k===v)return dull()
 let q=R.next(s.blocks,i,k)
 change({blocks:q},221+111*Math.abs(k-v)+(q[0]===4?331:0),'move',()=>{
  if(R.escaped(s)){fx('unlock');aim('free',1008,Math.PI-.452)}
  else fx('snap')
 })
}
function latch(d){
 if(!R.escaped(s)||!(d===-1?R.painted(s):R.crossed(s)))return dull()
 let released=R.next(s.released,d<0?0:1,true)
 if(released.every(Boolean)){select('');aim('stand',908)}
 change({released},released.every(Boolean)?1578:537,'snap',()=>{
  if(R.raised(s)){fx('unlock');aim('sight',924)}
  else {bell(0,0,.68);aim('free',720,d*1.197)}
 })
}
function insert(d){
 if(!R.ready(s))return dull()
 if(s.drive){
  if(s.lid===1&&!s.shutter||R.over(s))return aim(R.over(s)?'end':R.spread(s)?'lower':'map')
  if(d!==s.drive)return aim(side(s.drive))
  return crank()
 }
 if(!s.key||active!=='key')return dull()
 select('')
 aim('wide',756)
 change({drive:d,drawer:false},1284,'move',()=>{fx('snap');aim(side(d),751)})
}
function crank(step=.25){
 if(!s.drive||R.over(s))return
 const last=s.lid===1,k=last?'jack':'lid'
 if(last&&!s.shutter)return aim(R.spread(s)?'lower':'map')
 let u=clamp(s[k]+step,0,1)
 if(u===s[k])return dull()
 if(u===1)aim(last?'end':'lid',1191)
 change({[k]:u},Math.max(530,Math.abs(u-s[k])*3310)+(u===1?1132:0),u===1?'raise':'ratchet',()=>{
  if(u<1)return fx('snap')
  if(last)finish()
  else {fx('unlock');aim('map',1460)}
 })
}
function island(i,n=1,travel=false){
 if(R.moored(s))return
 let start=s.harbor
 if(start<0){
  if(i===4&&active==='boat'&&s.boat){
   select('');change({harbor:4},849,'glass',()=>bell(2,0,.6))
  }else if(i===4){
   if(!s.boat)aim('tide')
   else dull()
  }else{
   change({angles:R.next(s.angles,i,s.angles[i]+n)},437,'move')
  }
  return
 }
 if(i===start)return dull()
 if(travel){
  if(!R.connected(start,i,s.angles))return dull()
  let turn=mod(R.bearing(start,i)-s.heading+2,4)-2
  let lamps=s.lamps|R.flame(i),lit=lamps!==s.lamps
  change({harbor:i,lamps,heading:s.heading+turn},684+Math.abs(turn)*179,'wave',()=>{
   if(R.moored(s)){fx('unlock');aim('map',366)}
   else if(lit){bell(1);bell(4,.226)}
   else bell(0,0,.322)
  })
 }else change({angles:R.next(s.angles,i,s.angles[i]+n)},375+Math.abs(n)*53,'move',()=>fx('snap'))
}
function split(i){
 if(!R.moored(s))return
 let bails=R.next(s.bails,i,true)
 if(!bails.every(Boolean))return change({bails},309,'snap')
 aim('wide',889)
 change({bails},3507,'raise',()=>{fx('unlock');aim('lower',1424)})
}
function star(i,n){
 change({stars:R.next(s.stars,i,s.stars[i]+n)},303,'tick',()=>{
  if(R.guided(s))fx('unlock')
  else bell(i,0,.26)
 })
}
function reed(){
 if(!R.guided(s))return dull()
 change({shutter:true},2339,'raise',()=>{bell(2);bell(0,.332)})
}
let openingShot
function finish(){
 fx('final');look=null;ending=clock();focus='end';openingShot={...view}
 select('');hush()
 $('gallery').hidden=false
}
function stopFilm(){
 if(!ending)return
 ending=0
 $('end').classList.remove('open')
 inventory()
}
function performanceShot(ms){
 let t=ms-ending
 // An uninterrupted move from the assembly through the two voices and back.
 let top=shot('chorus',s),near=shot('detail',s),wide=shot('end',s)
 function pass(from,to,k){
  let u=smooth(clamp(k,0,1)),v={}
  for(let name in to)v[name]=mix(from[name]||0,to[name],u)
  v.a=from.a+spin(from.a,to.a)*u
  return v
 }
 if(t<2890)view=pass(openingShot,top,t/2890)
 else if(t<5590)view=pass(top,near,(t-2890)/2700)
 else if(t<6810)view=near
 else if(t<11810)view=pass(near,wide,(t-6810)/5000)
 else view=wide
 $('end').classList.toggle('open',t>9700&&t<14300&&!hidden)
 if(t>15700)stopFilm()
}


function focusSight(a,h){
 view=finder(clamp(a,-.941,.329),clamp(h,.006,.577))
 dirty=true
}
function align(x,y){
 let dx,dy
 function closest(){
  let best=Infinity,j=-1
  for(let i=0;i<3;i++)if(!(s.fix&(1<<i))){
   let [u,v]=project('pole'+i,0,0,.018)
   let dist=Math.hypot(u-innerWidth/2,v-innerHeight/2)*view.size/innerHeight
   if(dist<best){best=dist;j=i}
  }
  return [j,best]
 }
 if(x!=null){
  let k=view.size/(innerHeight*1.47)
  focusSight(view.a+(innerWidth*.5-x)*k,view.h+(y-innerHeight*.5)*k)
 }
 render(view,now,true)
 let [j,dist]=closest()
 if(dist>.157||j<0)return
 const fix=s.fix|(1<<j)
 let [a,h]=[[.1183,.0683],[-.2338,.1244],[-.7673,.3197]][j]
 look={from:{...view},to:finder(a,h),time:237,start:clock()}
 bell(1+j);change({fix},fix===7?1695:437,'glass',()=>{
  if(fix===7){fx('unlock');aim('free',978,1.099)}
 })
}
// Hit zones are expressed in the local moving frames of the mechanisms.
function act(a,drag={}){
 let {name,i}=a,n=drag.n,sg=drag.reverse?-1:1
 switch(name){
 case 'pull':return drawer()
 case 'get':return acquire(i)
 case 'sail':case 'ship':return sail(drag.left?-1:1)
 case 'bar':return rail(i,n)
 case 'dot':return lace(i)
 case 'block':return block(i,n)
 case 'fish':case 'undo':case 'ring':
  if(!R.escaped(s))return dull()
  if(focus==='left'||focus==='right')return aim(name==='ring'?'crane':'river')
  if(name==='undo')return undo()
  if(name==='fish')return fish(i)
  return ring(i,n||sg)
 case 'pin':return latch(i)
 case 'drive':if(R.stage(s)==='sight')return aim('sight');return insert(i)
 case 'handle':return crank(n||.25)
 case 'isle':{
  if(s.harbor===i&&typeof drag.destination==='number')return island(drag.destination,1,true)
  let j=R.connected(s.harbor,i,s.angles)
  return island(i,n||sg,drag.travel||(s.harbor>=0&&j&&drag.center&&!n))
 }
 case 'bail':return split(i)
 case 'star':return star(i,n||sg)
 case 'reed':return reed()
 case 'crescent':return aim('atlas',1305)
 case 'lift':return aim(side(s.drive),1040)
 case 'return':if(R.spread(s)){select('');aim('lower',1233)}else back();break
 }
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

function turnSide(step){
  let q=mod(Math.round(view.a/Q)+step,4)
  aim(['tide','right',R.traced(s)&&!s.drive?'bolt':'rear','left'][q])
}
function closeView(){
 return focus!=='free'||(look?.to||view).size<shot('free',s,view.a).size*.8
}
function cameraEdge(x,y){
 return closeView()?rim(x,y):0
}
function tap(x,y,reverse=false){
 if(intro||paused||op)return
 if(focus==='sight')return align(x,y)
 let a=hit(s,focus,x,y)
 if(a&&a.name!=='return'){
  let center=a.name==='isle'&&coord(a.o,x,y,a.z).setZ(0).length()<.396
  return act(a,{reverse,center})
 }
 let edge=cameraEdge(x,y)
 if(edge===2)return back()
 if(edge)return turnSide(edge)
 if(focus!=='free')return
 let name=identify(s,x,y)
 if(!name)return
 if(name==='map'&&R.spread(s))name='lower'
 if(name==='tide'&&s.drawer&&focus!=='tools')name='tools'
 if(name==='rear'&&R.traced(s)&&!s.drive)name='bolt'
 if(name==='lower'&&!R.spread(s))name=s.lid?'map':'tide'
 if(closeView()){
  const to=shot(name,s)
  if(to.size>view.size*1.04||Math.abs(spin(view.a,to.a))>.83)return
 }
 aim(name)
}
function pointAngle(o,x,y,z){
 let v=coord(o,x,y,z);return Math.atan2(v.x,v.y)
}
function anchor(a){return a.name==='handle'?'drive'+a.i:a.o}
function zoom(k,x=innerWidth/2,y=innerHeight/2){
 if(ending&&!paused)stopFilm()
 if(held&&!paused){Bench.closer(k);paint=true;return}
 if(focus==='sight')return
 if(intro||paused||op||pen?.preview||pen?.interim)return
 look=null
 let h=view.size,v=clamp(h*k,2.151,Math.max(19,18/aspect()))
 let d=(y/innerHeight-.5)*(h-v)
 view.x+=clamp((x/innerWidth-.5)*aspect()*(h-v),-2,2)
 view.y-=Math.cos(view.h)*d
 view.z+=Math.sin(view.h)*d
 view.x=clamp(view.x,-7,7);view.y=clamp(view.y,.78,8);view.z=clamp(view.z,-7,7);view.size=v
 if(focus==='free'&&v<7)snug()
 else if(focus==='free')$('back').hidden=!active&&!closeView()
 paint=true;hush()
}
function snug(){
 let i=mod(Math.round(view.a/Q),4)
 focus=view.h>.784&&s.lid===1?(R.spread(s)?'lower':'map'):['tide','right',R.traced(s)&&!s.drive?'bolt':'rear','left'][i]
 inventory()
}
function pan(dx,dy,begin){
 look=null
 let w=begin.size/innerHeight
 view.x=clamp(begin.x-w*dx,-7.41,7.41)
 view.y=clamp(begin.y+w*dy*Math.cos(begin.h),.7,8.1)
 view.z=clamp(begin.z-w*dy*Math.sin(begin.h),-7.3,7.3)
 paint=true
}
const pointers=new Map()
let pinch=0,mid=null
function midpoint(){
 let [a,b]=[...pointers.values()]
 return {x:(a.x+b.x)*.5,y:(a.y+b.y)*.5}
}
function separation(){let [a,b]=[...pointers.values()];return Math.hypot(a.x-b.x,a.y-b.y)}
function down(e){
 stopFilm()
 reflect()
 if(intro||paused||op||e.button===2)return
 if(!held&&look&&clock()-look.start<look.time*.76)return
 if(look){view=look.to;look=null;dirty=true}
 audio()
 let x=e.clientX,y=e.clientY,id=e.pointerId
 main.setPointerCapture(id);pointers.set(id,{x,y})
 if(pointers.size>1){pinch=separation();mid=midpoint();pen=hand=null;pose(s);dirty=true;return}
 if(held){hand={x,y,id,motion:0};return}
 let a=hit(s,focus,x,y)
 if(e.button===1||e.shiftKey)a=null
 pen={id,x,y,a,from:{...view},move:false,pan:e.button===1||e.shiftKey,reverse:e.altKey,delta:0}
 if(a){
  // Grab against the plane at pointer down. A turning piece must not move its own measuring frame.
  const matrix=P[anchor(a)].matrixWorld.clone(),inverse=matrix.clone().invert()
  pen.base={matrixWorld:matrix,worldToLocal:v=>v.applyMatrix4(inverse)}
  pen.depth=a.name==='handle'?a.z+.201:a.z
  pen.angle=pointAngle(pen.base,x,y,pen.depth)
  pen.p=coord(pen.base,x,y,pen.depth)
 }
 magnify(x,y)
}
function preview(q){
 pen.preview={...s,...q}
 pose(pen.preview,pen.preview,1,now)
 dirty=true
}
function follow(part,progress){
 let t=clamp(progress,0,1)
 pen.progress=t
 pen.interim=true
 pose({...s,...part},s,t,now)
 dirty=true
}
function detent(p,value){
 if((p.stop||0)!==value)fx('tooth')
 p.stop=value
}
function move(e){
 if(paused||intro)return
 let x=e.clientX,y=e.clientY,id=e.pointerId
 if(pointers.has(id))pointers.set(id,{x,y})
 if(pointers.size>=2){
  let dis=separation(),at=midpoint()
  if(pinch>1&&dis>1){
   zoom(pinch/dis,at.x,at.y)
   if(!held&&focus!=='sight'&&mid)pan(at.x-mid.x,at.y-mid.y,{...view})
  }
  pinch=dis;mid=at;return
 }
 if(held){
  if(hand?.id===id){
   let dx=x-hand.x,dy=y-hand.y
   Bench.tumble(dx,dy);hand.motion+=Math.hypot(dx,dy);hand.x=x;hand.y=y
   dirty=true
  }
  return
 }
 magnify(x,y)
 if(op||look)return
 if(!pen){
  let a=hit(s,focus,x,y)
  reflect(e.pointerType==='mouse'?a:null)
  let edge=focus==='sight'?0:cameraEdge(x,y)
  main.style.cursor=a&&a.name!=='return'?'pointer':edge?navCursor(edge):active==='loupe'?'crosshair':'grab'
  return
 }
 if(pen.id!==id)return
 let dx=x-pen.x,dy=y-pen.y,p=pen
 if(!p.move&&Math.hypot(dx,dy)<(e.pointerType==='touch'?10:5))return
 if(!p.move&&!p.a&&!p.pan&&focus!=='sight'&&focus!=='free'&&Math.hypot(dx,dy)<(e.pointerType==='touch'?17:11))return
 p.move=true;hush()
 if(focus==='sight'){
  let scale=view.size/(innerHeight*1.865)
  return focusSight(p.from.a+dx*scale,p.from.h-dy*scale)
 }
 if(p.pan)return pan(dx,dy,p.from)
 let a=p.a
 if(active==='loupe'&&['rear','atlas'].includes(focus))return
 if(!a){
  let v=p.from
  let k=Math.max(1,innerWidth*.233),t=clamp(Math.hypot(dx,dy)/(innerHeight*.485),0,1)
  let h=clamp(v.h+dy*2.15/innerHeight,.032,1.567),ang=v.a-dx/k
  let wide=shot('free',s,ang)
  if(focus==='free'){
   // Rotate the previously panned point in cabinet space, preserving radius and height.
   const delta=ang-v.a,c=Math.cos(delta),sn=Math.sin(delta)
   view={...v,a:ang,h,x:v.x*c-v.z*sn,z:v.z*c+v.x*sn}
  }else view={...blend(v,wide,smooth(t)),a:ang,h}
  p.orbit=true;dirty=true;return
 }
 let {name,i}=a,r=coord(p.base,x,y,p.depth)
 if(name==='pull'&&R.dock(s)){
  let delta=dy*view.size/innerHeight
  follow({drawer:!s.drawer},s.drawer?-delta/1.413:delta/.62)
 }else if(name==='reed'&&R.guided(s)){
  follow({shutter:true},(r.y-p.p.y)/2.11)
 }else if(name==='pin'&&R.escaped(s)&&(i===-1?R.painted(s):R.crossed(s))){
  follow({released:R.next(s.released,i<0?0:1,true)},(p.p.y-r.y)/.461)
 }else if(name==='bar'){
  let u=(r.y-p.p.y)/.195
  p.n=Math.round(u)
  let tide=R.bar(s.tide,i,u)
  detent(p,Math.round(tide[i]-s.tide[i]))
  preview({tide})
 }else if(name==='block'){
  let u=coord('rear',x,y,.264),v=coord('rear',p.x,p.y,.264)
  let t=(R.pieces[i][0]?v.y-u.y:u.x-v.x)/.467
  p.n=Math.round(t)
  let [l,h]=R.reach(s.blocks,i)
  detent(p,Math.round(clamp(s.blocks[i]+t,l,h)-s.blocks[i]))
  preview({blocks:R.next(s.blocks,i,clamp(s.blocks[i]+t,l,h))})
 }else if(name==='sail'||name==='ship'){
  p.left=dx<0
  let j=s.ship+(p.left?-1:1)
  if(!R.dock(s)){
   if(s.tide[s.ship]===s.tide[j])follow({ship:j},Math.abs(r.x-p.p.x)/.814)
   else if(p.interim)follow({},0)
  }
 }
 else if(name==='isle'&&s.harbor===i){
  let b=hit(s,focus,x,y);p.destination=b?.name==='isle'?b.i:undefined
 }else if(['handle','ring','isle','star'].includes(name)){
  if(name==='ring'&&focus!=='crane')return
  if(name==='handle'&&(R.over(s)||s.lid===1&&!s.shutter))return
  let u=pointAngle(p.base,x,y,p.depth)
  p.delta+=spin(p.angle,u);p.angle=u
  let d=p.delta/TAU
  if(name==='handle'){
   let k=s.lid<1?'lid':'jack'
   detent(p,Math.round(Math.min(1-s[k],Math.abs(d))*24))
   p.n=Math.max(.125,Math.round(Math.abs(d)*8)/8)
   preview({[k]:clamp(s[k]+Math.abs(d),0,.974)})
  }else{
   let k={ring:'ring',star:'stars',isle:'angles'}[name]
   let step=d*(name==='isle'?4:8)
   p.n=Math.round(step)||Math.sign(d)||1
   if(s.harbor<0&&name==='isle'&&i===4)return
   detent(p,Math.round(step))
   preview({[k]:R.next(s[k],i,s[k][i]+step)})
  }
 }
}
function endPointer(e){
 pointers.delete(e.pointerId)
 // A pinch or pan can end after its last frame was painted. Capture the final
 // transform when the last finger lifts, after any release action has committed.
 if(!pointers.size)queueMicrotask(bookmark)
 if(held){
  if(hand?.id===e.pointerId&&hand.motion<5&&e.type==='pointerup'&&rim(e.clientX,e.clientY,false))showItem()
  hand=null;return
 }
 if(!pen||pen.id!==e.pointerId)return
 let p=pen;pen=null
 if(op||intro||paused)return
 if(p.preview||p.interim){pose(s);dirty=true}
 if(e.type==='pointercancel')return
 if(!p.move)return tap(p.x,p.y,p.reverse)
 if(focus==='sight')return align()
 if(p.orbit){
  focus='free';inventory()
  if(view.size<6.99)snug()
  return
 }
 if(!p.a||p.pan||active==='loupe'&&['rear','atlas'].includes(focus))return
 if(p.a.name==='handle'&&(R.over(s)||s.lid===1&&!s.shutter))return
 if(p.a.name==='sail'&&Math.abs(e.clientX-p.x)<12)return
 if(p.interim&&p.progress<.095)return
 act(p.a,p)
 if(op&&p.interim){
  op.seek=p.progress
  op.span=Math.max(153,op.span*(1-p.progress))
 }
 if(op&&p.preview){
  op.prev=p.preview
  if(['bar','block','ring','isle','star'].includes(p.a.name))op.span=Math.min(209,op.span)
 }
}
main.onpointerdown=down;main.onpointermove=move;main.onpointerup=endPointer;main.onpointercancel=endPointer
main.onlostpointercapture=e=>{if(pointers.has(e.pointerId))endPointer({type:'pointercancel',pointerId:e.pointerId})}
main.oncontextmenu=e=>{e.preventDefault();if(!paused)back()}
main.addEventListener('wheel',e=>{e.preventDefault();zoom(Math.exp(clamp(e.deltaY*(e.deltaMode?.036:.00116),-.464,.464)),e.clientX,e.clientY)},{passive:false})

function settings(){
 for(let k of ['sound','amb','ex']){
  let v=$(k)
  v.value=prefs[k];v.oninput=()=>{prefs[k]=+v.value;apply()}
 }
 function apply(){
  levels(prefs.sound/100,prefs.amb/100)
  opts.exposure=prefs.ex/100
  $('quality').textContent=['Low','High','Fine'][prefs.quality]
  if(opts.quality!==prefs.quality){opts.quality=prefs.quality;resize();dirty=true}
  paint=true;write('options',prefs)
 }
 apply()
 $('quality').onclick=()=>{prefs.quality=(prefs.quality+1)%3;apply()}
 $('full').onclick=async()=>{
  try{if(document.fullscreenElement)await document.exitFullscreen()
  else await document.documentElement.requestFullscreen()}catch{$('full').textContent='Unavailable'}
 }
 const update=()=>$('full').textContent=document.fullscreenElement?'Exit':'Enter'
 document.onfullscreenchange=update;update()
}
function page(which){
 for(let id of ['prefs','controls','erase'])$(id).hidden=id!==which
 $('saved').textContent=canSave?'Progress saves automatically on this device.':'This browser is blocking automatic saves.'
 $('gallery').hidden=!R.over(s)
}
let pauseStart=0
function pause(){
 reflect()
 if(intro)return
 clearTimeout(hold)
 if(held)showItem()
 paused=!paused;page('prefs');$('menu').hidden=!paused
 if(paused){pauseStart=clock();if(pen?.preview||pen?.interim)pose(s);pen=null;pointers.clear();hush();dirty=true}
 else{
  if(op)op.start+=clock()-pauseStart
  if(look)look.start+=clock()-pauseStart
  if(ending)ending+=clock()-pauseStart
 }
 $('glass').hidden=paused||active!=='loupe';inventory()
}
function restart(){
 s=R.begin();op=look=null;ending=0;$('end').classList.remove('open')
 paused=true;pause();hidden=false;select('');save();pose(s);aim('free',987)
}
$('start').onclick=begin
$('back').onclick=back
$('ask').onclick=()=>hint()
$('more').onclick=()=>hint(true)
$('dismiss').onclick=hush
$('pause').onclick=$('resume').onclick=pause
$('reset').onclick=()=>page('erase')
$('tutorial').onclick=()=>page('controls')
$('cancel').onclick=$('return').onclick=()=>page('prefs')
$('gallery').onclick=()=>{pause();finish()}
$('restart').onclick=restart
window.addEventListener('keydown',e=>{
 if(e.repeat||e.ctrlKey||e.metaKey||e.altKey)return
 let k=e.key.toLowerCase()
 if(held){
  if(k==='escape'||k===' '||k==='backspace'){e.preventDefault();showItem()}
  else if(k==='+'||k==='=')zoom(.87)
  else if(k==='-')zoom(1.15)
  else if(k.startsWith('arrow')){Bench.tumble(k==='arrowright'?29:k==='arrowleft'?-29:0,k==='arrowup'?-29:k==='arrowdown'?29:0);dirty=true}
  return
 }
 if(k==='escape'){if(tips)hush();else pause();return}
 if(intro||paused||op)return
 if(ending){stopFilm();if(k===' ')return e.preventDefault()}
 if(k==='h'){hint(!!tips);return}
 if(k==='f'){hidden=!hidden;inventory();return}
 if(k===' '||k==='backspace'){e.preventDefault();back();return}
 if(k==='l'&&s.loupe)return select(active==='loupe'?'':'loupe')
 if(k==='z'&&R.escaped(s)&&!R.crossed(s)&&(focus==='right'||focus==='river'))return undo()
 if(k==='+'||k==='=')zoom(.87)
 if(k==='-')zoom(1.15)
 if(focus==='sight'&&k.startsWith('arrow')){e.preventDefault();focusSight(view.a+(k==='arrowright'?.079:k==='arrowleft'?-.079:0),view.h+(k==='arrowup'?.064:k==='arrowdown'?-.064:0));align();return}
 if(k==='arrowup'&&s.lid===1)return aim(R.spread(s)?'lower':'map')
 if(k==='arrowleft'||k==='arrowright')turnSide(k==='arrowleft'?-1:1)
})
window.onresize=()=>{
 if(!view)return
 resize();dirty=true
 if(held||ending)return
 aim(focus,0,view.a)
 if(active==='loupe')magnify(innerWidth/2,innerHeight/2)
}
window.addEventListener('pagehide',bookmark)
document.onvisibilitychange=()=>{
 if(document.hidden){
  clearTimeout(hold)
  if(pen?.preview||pen?.interim){pose(s);dirty=true}
  pointers.clear();hand=pen=null
  bookmark()
 }
 audioVisibility(document.hidden)
}
function draw(ms,force=false){
 now=ms;let fresh=force||dirty
 if(!paused){
  if(op){
   let k=clamp((ms-op.start)/op.span,0,1)
   if(k===1)complete()
   else pose(s,op.prev,op.prev.fix!==s.fix&&s.fix===7?smooth(clamp((k-.34)/.66,0,1)):mix(op.seek||0,1,smooth(k)),ms)
   fresh=true
  }
  if(look){
   let t=clamp((ms-look.start)/look.time,0,1)
   view=blend(look.from,look.to,t)
   if(t>=1){view=look.to;look=null}
   fresh=true
  }
  if(!intro&&R.over(s)&&!op){
   song(1,ms);fresh=true
   if(ending)performanceShot(ms)
  }
  if(!intro)shore(false,R.over(s))
 }
 main.setAttribute('aria-busy',op||look?'true':'false')
 if(fresh||paint){
  view.ending=R.over(s)&&!intro?.31:0
  render(held?Bench.camera():view,ms,fresh)
  bookmark()
  dirty=paint=false
 }else if(!paused&&ms-last>39)air(ms)
 else return
 last=ms
}
function loop(t){
 if(!(DEBUG&&window.manual))draw(t)
 requestAnimationFrame(loop)
}
function stateAt(state,name){
 if(held)showItem()
 s=structuredClone(state);intro=false;paused=false;op=look=pen=null;ending=0
 hidden=false;$('title').hidden=true;$('menu').hidden=true;$('end').classList.remove('open')
 hush();select('');pose(s);aim(name||resumeView(),0);draw(clock(),true)
}
function settle(){
 let safeguard=0
 while((op||look)&&safeguard++<12){
  if(look){view=look.to;look=null}
  if(op)complete()
 }
 draw(clock(),true)
}
async function load(){
 let old=read('options')
 if(old)prefs={...prefs,...old}
 opts.quality=prefs.quality
 await init();settings()
 saved=read('session')
 if(!saved){try{saved=JSON.parse(localStorage.getItem('nacreClock.session'))}catch{}}
 if(saved?.v===1){$('start').textContent='Continue'}
 view=shot('title',s)
 pose(s)
 draw(clock(),true)
 if(saved?.v===1){
  let button=$('start')
  button.onclick=()=>{
   s=saved;pose(s);begin()
  }
 }
 $('veil').style.opacity=0;setTimeout(()=>$('veil').hidden=true,1034)
 if(DEBUG)window.test={
  R,P,opts,draw,hit,act,tap,select,pose,aim,guide,project,stateAt,settle,
  get s(){return s},get focus(){return focus},get view(){return view},get op(){return op},get active(){return active},
  get list(){return targets(s,focus)},get hint(){return guide(s,focus,active)},get moving(){return !!look||!!op},
  at(name,i,dx=0,dy=0){
   let a=targets(s,focus).find(a=>a.name===name&&(i===undefined||a.i===i));if(!a)throw Error([focus,name,i])
   if(name==='ring')dx+=a.r-.159
   return project(a.o,a.x+dx,a.y+dy,a.z)
  }
 }
 requestAnimationFrame(loop)
}
load().catch(e=>{console.error(e);$('status').textContent='Nacre needs WebGL 2. Please open in Chrome, Edge or Safari.'})

