import {T,P,$,cam,init,render,resize,air,pointerLight,opts,clamp,mod,mix,TAU} from './engine'
import {fx,audio,bell,levels,shore,audioVisibility} from './sound'
import {pose,smooth,resist} from './mechanism'
import * as R from './logic.mjs'
import {shot,spin,blend,targets,hit,identify,project,coord,aspect,focusFor} from './views'
import {guide} from './guide'
const Q=Math.PI/2,clock=()=>performance.now(),main=$('world')
let s=R.begin(),view,focus='title',intro=true,paused=false,hidden=false,op=null,look=null,dirty=true,paint=true,pen=null,tips=0,last=0,canSave=true,ending=0,mark=null,noteTimer,prevBookmark='',history=[]
let prefs={sound:65,amb:42,ex:62,quality:1}
const read=k=>{try{return JSON.parse(localStorage.getItem('vesper.sunbird.'+k))}catch{return null}}
function write(k,v){try{localStorage.setItem('vesper.sunbird.'+k,JSON.stringify(v))}catch{canSave=false}}
function save(){write('session',s)}
function bookmark(){
 if(!canSave||intro||op||look||paused||pen||ending||pointers.size)return
 let snap={position:JSON.stringify(s),focus,aspect:aspect(),view:{...view}}
 let key=JSON.stringify(snap)
 if(key!==prevBookmark){write('view',snap);prevBookmark=key}
}
function hud(){
 $('hud').hidden=intro||hidden||paused||!!ending
 $('back').hidden=!closeView()
 $('undo').hidden=!history.length||focus==='free'||s.final
}
function reflect(a){
 if(pointerLight(a&&!intro&&!op&&!look&&!paused?a.o:''))paint=true
}
function hush(){delete $('clue').dataset.high;tips=0;mark=null;$('clue').hidden=$('mark').hidden=true}
function hint(more=false){
 if(intro||paused||op||ending)return
 hidden=false;hud()
 if(!more&&tips){hush();return}
 tips=more?Math.min(3,tips+1):1
 let {words,target,last,action}=guide(s,focus,tips-1)
 if(target&&tips>=2&&(target!==focus||tips===3))aim(target)
 $('clue').hidden=false;$('words').textContent=words;$('more').hidden=last
 mark=action;marker()
}
function realTarget(a){
 return targets(s,focus).find(t=>t.name===a.name&&t.i===a.i&&(!['slide','beam','orbit','cast'].includes(t.name)||t.n===a.n))
}
function xy(t){
 return project(t.o,t.x+(t.inner?(t.r+t.inner)*.5:0),t.y,t.z)
}
function marker(){
 const e=$('mark')
 let target=mark&&!look&&!op&&realTarget(mark)
 e.hidden=!target
 if(!target)return
 let [x,y]=xy(target);$('clue').dataset.high=y>innerHeight*.65?'yes':'no';e.style.left=x+'px';e.style.top=y+'px'
}
function aim(name,time,angle){
 reflect()
 let to=shot(name,s,angle)
 if(time===undefined)time=clamp(427+221*Math.abs(spin(view.a,to.a))+202*Math.abs(to.h-view.h)+27*Math.abs(to.x-view.x),440,1180)
 focus=name;look={from:{...view},to,time,start:clock()}
 if(!time){view=to;look=null}
 hud();dirty=true
}
function back(){
 if(intro||op||paused)return
 if(tips){hush();return}
 if(ending){stopFilm();return}
 if(focus.endsWith('Top')&&!s.lid){aim('drawer');return}
 if(['lock','planets'].includes(focus)){aim('roof');return}
 aim('free',678,view.a)
}
function begin(){
 if(!intro||!view)return
 audio();fx('glass');intro=false;$('title').classList.add('out')
 setTimeout(()=>$('title').hidden=true,630)
 let old=read('session')
 if(old?.v===3){s=old;pose(s)}
 let snap=read('view')
 if(snap?.position===JSON.stringify(s)&&snap.view&&[snap.view.a,snap.view.x,snap.view.z,snap.view.h,snap.view.y,snap.view.size].every(Number.isFinite)){
  aim(snap.focus,982,snap.view.a)
  if(Math.abs(snap.aspect-aspect())<.024)look.to=snap.view
 }else aim(old?.v===3?focusFor(s):'free',995)
 hud();save()
}
function stopFilm(){ending=0;dirty=true;$('end').classList.remove('open');hud()}
function finale(){
 ending=clock();hush();look=null;hud()
 fx('final');view=shot('solo',s);dirty=true
}
function movie(t){
 let age=t-ending
 let list=[[0,'solo'],[3580,'bird'],[7630,'portrait'],[10580,'wide'],[17200,'final']]
 for(let j=1;j<list.length;j++){
  let [a,l]=list[j-1],[b,r]=list[j]
  if(age<=b){
   let from=shot(l,s),to=shot(r,s),v=clamp((age-a)/(b-a),0,1)
   view={};for(let k in to)view[k]=mix(from[k]||0,to[k],smooth(v))
   break
  }
 }
 if(age>10500)$('end').classList.add('open')
 if(age>18600){stopFilm();aim('final',0)}
}
const timings={folio:2942,cast:312,move:207,zero:521,drawer:1030,key:1586,ward:219,mass:266,hook:397,mask:342,flip:550,pawl:394,pin:143,handle:1782,roll:285,reflector:247,drum:256,play:3948,note:215,pendant:2451,fin:1657,slide:237,split:2216,orbit:351,sun:2244,beam:299,dawn:3567}
function effect(a){
 const name=a.name
 if(name==='play'){
  for(let j=0;j<6;j++)bell(R.melody[j],j*.658,1)
  fx('ratchet');return
 }
 if(name==='note')return bell(a.i)
 fx(({zero:'move',move:'wood',pin:'silk',folio:'city',cast:'cast',drawer:'unlock',key:'glass',ward:'tooth',hook:'snap',flip:'glass',pawl:'snap',handle:'raise',roll:'roll',reflector:'glass',drum:'tooth',pendant:'raise',fin:'ratchet',slide:'slide',split:'raise',sun:'raise',beam:'tooth',dawn:'unlock',orbit:'orbit'})[name]||'tick')
}
function act(a){
 if(!a||op||paused||intro||ending)return
 hush();reflect()
 let next=R.step(s,a)
 if(!next){
  if(a.name==='note')bell(a.i)
  else {
   fx('fail')
   if(['move','slide','roll','cast','play','pin','beam','zero','hook'].includes(a.name)){
    op={prev:s,a,blocked:true,span:236,start:clock()};dirty=true
   }
  }
  return false
 }
 let b=s
 if(['move','cast','zero','ward','mass','hook','flip','mask','pin','roll','reflector','drum','slide','orbit','beam','note'].includes(a.name)&&R.stage(b)===R.stage(next)&&next.opened.join()===b.opened.join()&&next.wing.join()===b.wing.join()&&next.glass===b.glass&&R.balanced(next)===R.balanced(b)&&R.landed(next)===R.landed(b)&&R.lit(next)===R.lit(b)){
  history.push({s:b,focus,a})
  if(history.length>196)history.shift()
 }else history=[]
 let span=timings[a.name]||287
 if(a.name==='ward'||a.name==='drum')span*=Math.min(2,Math.sqrt(Math.abs(a.n||1)))
 if(a.name==='beam'&&b.wing.join()!==next.wing.join())span=1238
 let unlock=a.name==='ward'&&s.opened.join()!==next.opened.join()
 if(unlock)span=2414
 op={prev:s,a,span,start:clock()}
 s=next;save();hud()
 effect(a)
 if(unlock){aim(a.i<3?'west':'east',1092);fx('tambour')}
 if(a.name==='folio')aim('city',1821)
 if(a.name==='handle')aim('free',span,.237)
 if(a.name==='pendant')aim('roof',span)
 if(a.name==='key')aim('free',span,.181*R.side(a.i))
 if(a.name==='split')aim('roof',span)
 if(a.name==='sun')aim('light',span)
 if(a.name==='dawn')aim('solo',span)
 dirty=true
 return true
}
function undo(){
 if(!history.length||op||paused||intro||s.final)return
 let prev=history.pop()
 hush()
 aim(prev.focus,focus===prev.focus?0:550)
 s=prev.s;save();pose(s);hud();fx('tick');dirty=true
}
function complete(){
 let {prev:b,a,blocked}=op
 op=null
 pose(s);dirty=true
 if(blocked)return
 let unlocked=R.stage(s)!==R.stage(b)
 if(unlocked&&['move','ward','hook','pin','roll','reflector','note','slide','orbit'].includes(a.name))fx('unlock')
 switch(a.name){
  case 'drawer':aim('drawer',780);break
  case 'key':aim(a.i?'eastTop':'westTop',866);break
  case 'ward':if(s.opened.join()!==b.opened.join())fx('snap');break
  case 'hook':case 'mass':if(R.balanced(s)){fx('unlock');aim(s.glass===2?'loom':s.opened[1]?'east':!s.docked[1]?'drawer':'eastTop',1114)}break
  case 'mask':case 'flip':if(b.glass!==s.glass){fx('unlock');if(s.glass===2)aim(R.balanced(s)?'loom':s.opened[0]?'west':s.docked[0]?'westTop':'drawer',1123)}break
  case 'pin':if(R.woven(s))fx('unlock');break
  case 'cast':if(R.shaded(s)){fx('unlock');aim('handles',1712)}break
  case 'handle':aim(a.i?'mirrors':'dice',1013);break
  case 'roll':case 'reflector':
   if(a.name==='roll'?R.landed(s):R.lit(s)){
    fx('unlock')
    if(R.landed(s)&&R.lit(s))aim('score',1476)
    else aim(!R.spread(s)?'handles':R.landed(s)?'mirrors':'dice')
   }break
  case 'play':if(s.music.length!==6)aim('bells',1263);break
  case 'fin':if(s.fin.every(Boolean))aim('lock',1172);break
  case 'split':aim('planets',1078);break
  case 'dawn':finale();break
 }
 hud()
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
  let shortcut=['handles',s.pull[1]?'mirrors':'east','score',s.pull[0]?'dice':'west']
  let idx=shortcut.indexOf(focus==='oblique'?'dice':focus),spread=s.pull.some(Boolean)
  let q=mod((spread&&idx>=0?idx:Math.round(view.a/Q))+step,4)
  aim(spread?shortcut[q]:['front','east',s.folio?'city':'loom','west'][q])
}
function closeView(){
 return focus!=='free'||(look?.to||view).size<shot('free',s,view.a).size*.8
}
function cameraEdge(x,y){
 return closeView()?rim(x,y):0
}
function tap(x,y,alt=false){
 if(ending){stopFilm();return}
 let a=hit(s,focus,x,y)
 if(a){
  if(a.name==='cube')return aim(focus==='dice'?'oblique':'dice',493)
  if(a.name==='rack')return
  if(alt&&['ward','mask','drum','slide'].includes(a.name))a.n*=-1
  return act(a)
 }
 let edge=cameraEdge(x,y)
 if(edge===2)return back()
 if(edge)return turnSide(edge)
 if(focus!=='free')return
 const name=identify(s,x,y)
 if(!name)return
 if(closeView()){
  const to=shot(name,s)
  if(to.size>view.size*1.04||Math.abs(spin(view.a,to.a))>.83)return
 }
 aim(name)
}

const pointers=new Map()
function zoom(k,x=innerWidth/2,y=innerHeight/2){
 if(intro||paused||op||ending)return
 look=null
 let size=clamp(view.size*k,1.61,Math.max(28,23/aspect())),diff=view.size-size
 view.x+=diff*(x-innerWidth*.5)/innerHeight
 view.y-=diff*(y/innerHeight-.5)*Math.cos(view.h)
 view.z+=diff*(y/innerHeight-.5)*Math.sin(view.h)
 view.size=size;dirty=true
 if(focus==='free')$('back').hidden=!closeView()
}
function pan(dx,dy,v){
 let u=v.size/innerHeight
 view.x=clamp(v.x-u*dx,-10,10)
 view.y=clamp(v.y+u*dy*Math.cos(v.h),.34,10.1)
 view.z=clamp(v.z-u*dy*Math.sin(v.h),-9,8)
 dirty=true
}
function separation(){let [a,b]=[...pointers.values()];return Math.hypot(a.x-b.x,a.y-b.y)}
function midpoint(){let [a,b]=[...pointers.values()];return [(a.x+b.x)/2,(a.y+b.y)/2]}
function down(e){
 if(intro||paused)return
 if(ending){stopFilm();return}
 if(e.button===2)return back()
 if(e.button>1||op||look)return
 audio();main.setPointerCapture(e.pointerId)
 let x=e.clientX,y=e.clientY
 pointers.set(e.pointerId,{x,y})
 if(pointers.size>1){pen=null;pose(s);dirty=true;return}
 let a=hit(s,focus,x,y)
 pen={id:e.pointerId,x,y,a,v:{...view},pan:e.shiftKey||e.button===1,alt:e.altKey||e.ctrlKey,drag:false}
 if(a?.name==='pin')pen.last=coord('loom',x,y,.39)
 if(a&&['ward','drum'].includes(a.name))pen.center=project(a.o,0,0,a.z)
 reflect()
}
function drag(x,y){
 const {a,x:x0,y:y0,v,pan:p,local}=pen,dx=x-x0,dy=y-y0
 if(!pen.drag&&Math.hypot(dx,dy)<(!a&&!p&&focus!=='free'?12:6))return
 pen.drag=true
 hush()
 if(p)return pan(dx,dy,v)
 if(a){
  let {name,i,n,o,z}=a
  if(name==='ward'||name==='drum'){
   const [cx,cy]=pen.center, theta=Math.atan2(x-cx,cy-y)
   const t=(pen.twist||0)+spin(pen.theta??Math.atan2(x0-cx,cy-y0),theta),unit=TAU/(name==='ward'?8:12)
   pen.twist=t;pen.theta=theta
   n=Math.round(t/unit)
   let part=name==='ward'?'ward'+R.side(Math.floor(i/3))+'_'+i%3:o
   P[part].rotation.z=-unit*(name==='ward'?s.ward[Math.floor(i/3)][i%3]:s.drum[i])-t
   dirty=true;pen.preview=true
   pen.action=n?{name,i,n,twist:t}:null
  }else if(name==='cube'||name==='roll'){
   let delta=Math.abs(dx)>Math.abs(dy)?Math.sign(dx):5*Math.sign(dy)
   pen.action={name:'roll',i:s.die[0]+delta}
  }else if(name==='slide'||name==='rack'){
   let sign=i<2?-Math.sign(dy):Math.sign(dx)*(i%2?1:-1)
   pen.action=sign?{name:'slide',i,n:sign}:null
  }else if(name==='mass'){
   let q=targets(s,focus).filter(a=>a.name==='hook').map(a=>[Math.hypot(...xy(a).map((v,i)=>v-[x,y][i])),a.i]).sort((a,b)=>a[0]-b[0])[0]
   pen.mass=q[0]<.061*innerHeight?q[1]:null
   let at=coord('scale',x,y,.634)
   P[o].position.set(clamp(at.x,-2.286,2.286),clamp(at.y,-1.12,1.07),.634)
   dirty=true;pen.preview=true
  }else if(name==='pin'){
   const c=coord('loom',x,y,.39),from=pen.last
   let num=clamp(Math.ceil(Math.hypot(c.x-from.x,c.y-from.y)*9),1,64)
   for(let j=0;j<=num&&!R.woven(s);j++){
    let px=mix(from.x,c.x,j/num)/.627+3,py=1.5-mix(from.y,c.y,j/num)/.591
    let u=Math.round(px),v=Math.round(py),k=u+7*v
    if(u<0||u>6||v<0||v>3||Math.hypot(u-px,v-py)>.36||k===s.thread.at(-1))continue
    if(!R.extend(s.thread,k)&&s.thread.at(-2)!==k)continue
    if(op?.a.name==='pin')complete()
    act({name:'pin',i:k})
   }
   pen.last=c
  }else if(name==='mask'||name==='orbit'){
   pen.action={...a,n:name==='mask'?Math.sign(dx||-dy):n}
  }else pen.action=a
  return
 }
 let d=clamp(4.173*dx/innerWidth,-TAU,TAU)
 view.a=v.a-d;view.h=clamp(v.h+2.78*dy/innerHeight,.043,1.552)
 if(focus!=='free'){
  let q=shot('free',s,view.a)
  let amt=smooth(clamp(Math.hypot(dx,dy)/(innerHeight*.268),0,1))
  for(let key of ['x','y','z','size'])view[key]=mix(v[key],q[key],amt)
 }else{
  let cx=v.x*Math.cos(d)+v.z*Math.sin(d),cz=v.z*Math.cos(d)-v.x*Math.sin(d)
  view.x=cx;view.z=cz
 }
 dirty=true
}
function move(e){
 if(intro||paused||ending)return
 let x=e.clientX,y=e.clientY,id=e.pointerId
 if(pointers.size>=2&&pointers.has(id)){
  let d=separation(),a=midpoint()
  pointers.set(id,{x,y});let b=midpoint()
  zoom(d/Math.max(separation(),2),...b);pan(b[0]-a[0],b[1]-a[1],{...view});return
 }
 if(pen?.id===id){
  pointers.set(id,{x,y})
  if(!look&&(!op||pen.a?.name==='pin'&&op.a.name==='pin'))drag(x,y)
  return
 }
 let a=!op&&!look&&hit(s,focus,x,y)
 reflect(a)
 main.style.cursor=a?'pointer':navCursor(op||look?0:cameraEdge(x,y))
}
function up(e){
 pointers.delete(e.pointerId)
 if(pen?.id!==e.pointerId){if(!pointers.size)bookmark();return}
 let q=pen;pen=null
 if(q.drag&&!pointers.size)dirty=true
 if(q.preview){pose(s);dirty=true}
 if(e.type!=='pointerup'||paused||op||look)return
 if(!q.drag&&!q.pan){hush();tap(q.x,q.y,q.alt)}
 else if(q.drag){
  if(!q.a&&!q.pan){focus='free';hud()}
  if(q.action)act(q.action)
  if(q.mass!=null){
   let old=s,b=structuredClone(s);b.carried=q.a.i;s=b
   if(!act({name:'hook',i:q.mass}))s=old
   else if(history.length)history.at(-1).s=old
  }
 }
}
main.onpointerdown=down;main.onpointermove=move;main.onpointerup=main.onpointercancel=main.onlostpointercapture=up
main.onpointerleave=()=>reflect()
main.oncontextmenu=e=>e.preventDefault()
main.addEventListener('wheel',e=>{e.preventDefault();zoom(Math.exp(.00111*clamp(e.deltaY,-333,333)),e.clientX,e.clientY)},{passive:false})
function settings(){
 function apply(){
  levels(prefs.sound/100,prefs.amb/100)
  opts.exposure=prefs.ex/100
  $('quality').textContent=['Low','High','Fine'][prefs.quality]
  if(opts.quality!==prefs.quality){opts.quality=prefs.quality;resize();dirty=true}
  paint=true;write('options',prefs)
 }
 for(let k of ['sound','amb','ex']){
  let v=$(k)
  v.value=prefs[k];v.oninput=()=>{prefs[k]=+v.value;apply()}
 }
 apply()
 $('quality').onclick=()=>{prefs.quality=(prefs.quality+1)%3;apply()}
 $('full').onclick=async()=>{
  try{if(document.fullscreenElement)await document.exitFullscreen()
  else await document.documentElement.requestFullscreen()}catch{$('full').textContent='Unavailable'}
 }
 let update=()=>$('full').textContent=document.fullscreenElement?'Exit':'Enter'
 document.onfullscreenchange=update;update()
}
function page(which){
 for(let id of ['prefs','controls','erase'])$(id).hidden=id!==which
 $('saved').textContent=canSave?'Progress saves automatically on this device.':'This browser is blocking automatic saves.'
 $('gallery').hidden=!s.final||!!op
}
let pauseStart=0
function pause(){
 if(intro)return
 reflect();paused=!paused;page('prefs');$('menu').hidden=!paused
 if(paused){pauseStart=clock();if(pen?.preview)pose(s);pen=null;pointers.clear();hush();dirty=true}
 else{
  if(op)op.start+=clock()-pauseStart
  if(look)look.start+=clock()-pauseStart
  if(ending)ending+=clock()-pauseStart
 }
 hud()
}
function restart(){
 s=R.begin();history=[];op=look=null;stopFilm()
 if(paused)pause()
 hidden=false;save();pose(s);aim('free',987)
}
$('start').onclick=begin
$('back').onclick=back
$('undo').onclick=undo
$('ask').onclick=()=>hint()
$('more').onclick=()=>hint(true)
$('dismiss').onclick=hush
$('pause').onclick=$('resume').onclick=pause
$('reset').onclick=()=>page('erase')
$('tutorial').onclick=()=>page('controls')
$('cancel').onclick=$('return').onclick=()=>page('prefs')
$('gallery').onclick=()=>{pause();let prev=structuredClone(s);prev.final=0;op={prev,a:{name:'dawn'},span:2500,start:clock()};aim('solo',2490)}
$('restart').onclick=restart
window.addEventListener('keydown',e=>{
 let k=e.key.toLowerCase()
 if(k==='enter'&&intro){e.preventDefault();begin();return}
 if(intro)return
 if(k==='escape'){if(ending)stopFilm();else if(tips)hush();else pause();return}
 if(paused||ending||op||e.ctrlKey||e.metaKey)return
 if(k==='h')return hint(tips>0&&tips<3)
 if(k==='f'){hidden=!hidden;hud();return}
 if(k==='z')return undo()
 if(k===' '||k==='backspace'){e.preventDefault();back();return}
 if(k==='+'||k==='=')zoom(.87)
 if(k==='-')zoom(1.15)
 if(k==='arrowup')aim(s.lid?s.doors?s.rise?'light':'planets':'lock':'bird')
 if(k==='arrowdown')aim('free')
 if(k==='arrowleft'||k==='arrowright')turnSide(k==='arrowleft'?-1:1)
})
window.onresize=()=>{
 if(!view)return
 if(pen?.preview)pose(s)
 pointers.clear();pen=null
 resize();dirty=true
 if(!ending)aim(focus,0,view.a)
}
window.addEventListener('pagehide',bookmark)
document.onvisibilitychange=()=>{
 if(document.hidden){if(pen?.preview){pose(s);dirty=true}pointers.clear();pen=null;bookmark()}
 audioVisibility(document.hidden)
}
function draw(ms,force=false){
 let fresh=force||dirty
 if(!paused){
  if(look){
   let t=clamp((ms-look.start)/look.time,0,1)
   view=blend(look.from,look.to,t)
   if(t>=1){view=look.to;look=null}
   fresh=true
  }
  if(op){
   let k=clamp((ms-op.start)/op.span,0,1)
   if(k===1)complete()
   else if(op.blocked)resist(s,op.a,k)
   else pose(s,op.prev,k,op.a)
   fresh=true
  }
  if(ending){movie(ms);fresh=true}
  if(!intro)shore(!!ending||op?.a.name==='play',!!s.final)
 }
 main.setAttribute('aria-busy',op||look?'true':'false')
 if(fresh||paint){
  view.ending=s.final&&!intro?(op?.a.name==='dawn'?0:ending?smooth(clamp((ms-ending)/5330,0,1)):1):0
  render(view,ms,fresh);marker()
  bookmark();dirty=paint=false
 }else if(!paused&&ms-last>48)air(ms)
 else return
 last=ms
}
function loop(t){
 if(!(DEBUG&&window.manual))draw(t)
 requestAnimationFrame(loop)
}
function stateAt(state,name){
 s=structuredClone(state);intro=false;paused=false;op=look=pen=null;ending=0;history=[]
 hidden=false;$('title').hidden=true;$('menu').hidden=true;$('end').classList.remove('open')
 hush();pose(s);aim(name||focusFor(s),0);draw(clock(),true)
}
function settle(){
 for(let j=0;(op||look)&&j<10;j++){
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
 if(read('session')?.v===3)$('start').textContent='Continue'
 view=shot('title',s)
 pose(s);draw(clock(),true)
 $('start').disabled=false;$('veil').style.opacity=0;setTimeout(()=>$('veil').hidden=true,1034)
 if(DEBUG)window.test={
  R,P,opts,draw,hit,act,tap,pose,aim,guide,project,stateAt,settle,realTarget,xy,identify,focusFor,
  get s(){return s},get focus(){return focus},get view(){return view},get op(){return op},
  get list(){return targets(s,focus)},get hint(){return guide(s,focus,2)},get moving(){return !!look||!!op},
  at(name,i,n=1){return xy(realTarget({name,i,n}))}
 }
 requestAnimationFrame(loop)
}
load().catch(e=>{console.error(e);$('status').textContent='Vesper needs WebGL 2. Please open in Chrome, Edge or Safari.'})

