import {embers} from './embers'
import {T,P,$,cam,init,render,resize,air,pointerLight,opts,clamp,mod,mix,TAU} from './engine'
import {fx,audio,pluck,levels,shore,audioVisibility} from './sound'
import {pose,smooth,glow,playback,beat,shine} from './mechanism'
import * as R from './logic.mjs'
import {shot,spin,blend,targets,hit,identify,project,coord,aspect,focusFor,eye} from './views'
import {guide} from './guide'
const Q=Math.PI/2,clock=()=>performance.now(),main=$('world')
let s=R.begin(),view,focus='title',intro=true,paused=false,hidden=false,op=null,look=null,dirty=true,paint=true,pen=null,tips=0,last=0,canSave=true,ending=0,mark=null,prevBookmark='',history=[],seen=false
let prefs={sound:65,amb:42,ex:62,quality:1}
const read=k=>{try{return JSON.parse(localStorage.getItem('ember.lantern.'+k))}catch{return null}}
function write(k,v){try{localStorage.setItem('ember.lantern.'+k,JSON.stringify(v))}catch{canSave=false}}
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
function realTarget(a){return targets(s,focus).find(t=>t.k===a.k&&t.i===a.i)}
function xy(t){return project(t.o,t.x,t.y,t.z)}
function marker(){
 const e=$('mark')
 let target=mark&&!look&&!op&&realTarget(mark)
 e.hidden=!target
 if(!target)return
 let [x,y]=mark.k==='dial'&&mark.n<0?project(target.o,target.x,target.y-.32,target.z):xy(target);$('clue').dataset.high=y>innerHeight*.65?'yes':'no';e.style.left=x+'px';e.style.top=y+'px'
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
 aim('free',678,view.a)
}
function begin(){
 if(!intro||!view)return
 audio();fx('glass');intro=false;$('title').classList.add('out')
 setTimeout(()=>$('title').hidden=true,630)
 let old=read('session')
 if(old?.v===1){s=old;pose(s)}
 let snap=read('view')
 if(snap?.position===JSON.stringify(s)&&snap.view&&[snap.view.a,snap.view.x,snap.view.z,snap.view.h,snap.view.y,snap.view.size].every(Number.isFinite)){
  aim(snap.focus,982,snap.view.a)
  if(Math.abs(snap.aspect-aspect())<.024)look.to=snap.view
 }else aim(old?.v===1?focusFor(s):'free',995)
 hud();save()
}
function stopFilm(){ending=0;embers(0);if(s.final)pose(s);dirty=true;$('end').classList.remove('open');hud()}
function finale(){
 ending=clock();fx('final');hush();hud()
 R.art.song.forEach((d,i)=>pluck(d,1.2+i*beat*1.1,.7))
}
function movie(ms){
 let t=Math.max(0,(ms-ending)/1000);embers(t)
 const f=(name)=>shot(name,s)
 if(t<4)view=blend(f('lamp'),f('glow'),t/4)
 else if(t<9)view=blend(f('glow'),f('spring'),(t-4)/5)
 else view=f('spring')
 view.a+=.07*Math.sin(t*.5)
 $('end').classList.toggle('open',t>8.5)
 if(t>17.5){stopFilm();aim('free',1693)}
}
const timings={go:240,rewind:1100,hang:1500,stack:420,unlatch:1300,drum:330,lid:3600,dial:300,play:0}
const sound={go:'tick',rewind:'ratchet',hang:'move',stack:'wood',unlatch:'snap',drum:'tooth',lid:'raise',dial:'tooth'}
function act(a){
 if(!a||look||paused||intro||ending||s.final)return false
 if(op){if(a.k==='go'&&op.a.k==='go'||a.k==='drum'&&op.a.k==='drum'||a.k==='dial'&&op.a.k==='dial')complete();else return false}
 let next=R.act(s,a),k=a.k
 if(!next){fx('wood');return false}
 hush();reflect()
 let prev=s,span=timings[k]
 if(JSON.stringify(prev)!==JSON.stringify(next)){history.push({s:prev,focus});if(history.length>300)history.shift()}
 s=next;save()
 if(k==='play'){span=(prev.tape.length*beat+1.3)*1000;if(s.final)span+=600}
 if(k==='dial'&&s.shutter)span=1900
 if(k==='go'&&s.lit&&!prev.lit)span=900
 if(k==='hang'&&s.final)span=2600
 op={a,prev,start:clock(),span,col:-1}
 if(sound[k])fx(sound[k])
 if(k==='play')fx('raise')
 if(k==='lid')aim('top',900)
 if(k==='hang'&&focus!=='theatre'&&!s.final)aim(s.lamp?'theatre':'lamp',1200)
 if(k==='dial'&&s.shutter)aim('front',1700)
 hud();dirty=true
 return true
}
function undo(){
 if(intro||paused||ending||op||look||!history.length||s.final)return
 let snap=history.pop();hush();reflect();s=snap.s;pose(s);save();fx('tick')
 if(focus!==snap.focus)aim(snap.focus)
 hud();dirty=true
}
function complete(){
 const {a,prev}=op,k=a.k
 op=null;pose(s);dirty=true
 if(s.final){look=null;focus='free';finale();return}
 if(k==='play')fx(s.played?'unlock':'fail')
 else if(R.stage(s)!==R.stage(prev))fx('unlock')
 if(k==='go'&&s.lit&&!prev.lit)aim('free',1300,-.62)
 if(k==='stack'&&R.shadowed(s))aim('east',1500)
 if(k==='drum'&&R.counted(s))aim('top',1300)
 if(k==='lid')aim('field',1200)
 if(k==='play'&&s.played)aim(s.lamp===0?'lamp':'theatre',1400)
 hud()
}
function rim(x,y,turn=true){
 const u=Math.min(44,Math.max(18,innerWidth*.042)),v=Math.min(40,Math.max(18,innerHeight*.055))
 const side=x<u?-1:x>innerWidth-u?1:0
 if(side&&turn&&Math.abs(y-innerHeight*.5)<Math.min(105,innerHeight*.19))return side
 return side||y<v||y>innerHeight-v?2:0
}
function navCursor(edge){return edge===2?'zoom-out':edge===1?'e-resize':edge===-1?'w-resize':'grab'}
function turnSide(step){
 if(op||look||paused||ending)return
 aim(['front','east',s.lid?'lock':'rear','theatre'][mod(Math.round(view.a/Q)+step,4)])
}
function closeView(){return focus!=='free'||(look?.to||view).size<shot('free',s,view.a).size*.8}
function cameraEdge(x,y){return closeView()?rim(x,y):0}
function tap(x,y,alt){
 let a=hit(s,focus,x,y)
 if(a){
  if(a.k==='pawn')return
  if(alt&&['drum','dial','stack'].includes(a.k))a.n=-1
  return act(a)
 }
 const edge=cameraEdge(x,y)
 if(edge===2)return back()
 if(edge)return turnSide(edge)
 const name=identify(s,x,y)
 if(!name||name===focus)return
 return aim(name)
}
const pointers=new Map()
function zoom(k,x=innerWidth/2,y=innerHeight/2){
 if(intro||paused||op||look||ending)return
 look=null
 let size=clamp(view.size*k,1.5,Math.max(30,25/aspect())),diff=view.size-size
 view.x+=diff*(x-innerWidth*.5)/innerHeight
 view.y-=diff*(y/innerHeight-.5)*Math.cos(view.h)
 view.z+=diff*(y/innerHeight-.5)*Math.sin(view.h)
 view.size=size;dirty=true
 if(focus==='free')$('back').hidden=!closeView()
}
function pan(dx,dy,v){
 let u=v.size/innerHeight
 view.x=clamp(v.x-u*dx,-11,11)
 view.y=clamp(v.y+u*dy*Math.cos(v.h),.34,11)
 view.z=clamp(v.z-u*dy*Math.sin(v.h),-10,9)
 dirty=true
}
function separation(){let [a,b]=[...pointers.values()];return Math.hypot(a.x-b.x,a.y-b.y)}
function midpoint(){let [a,b]=[...pointers.values()];return [(a.x+b.x)/2,(a.y+b.y)/2]}
function down(e){
 if(intro||paused)return
 if(ending){stopFilm();return}
 if(e.button===2)return back()
 if(op&&['go','drum','dial','stack'].includes(op.a.k)&&clock()-op.start>=Math.min(op.span*.27,95))complete()
 if(e.button>1||op||look)return
 audio();main.setPointerCapture(e.pointerId)
 let x=e.clientX,y=e.clientY
 pointers.set(e.pointerId,{x,y})
 if(pointers.size>1){pen=null;pose(s);dirty=true;return}
 let a=hit(s,focus,x,y)
 pen={id:e.pointerId,x,y,a,v:{...view},pan:e.shiftKey||e.button===1,alt:e.altKey||e.ctrlKey,drag:false}
 reflect()
}
function drag(x,y){
 let q=pen,a=q.a,v=q.v,dx=x-q.x,dy=y-q.y
 if(!q.drag&&Math.hypot(dx,dy)<7)return
 if(!q.drag){hush();q.drag=true}
 if(q.pan||!a&&focus!=='free')return pan(dx,dy,v)
 if(!a){
  view.a=v.a-dx*4.19/innerWidth;view.h=clamp(v.h+dy*2.819/innerHeight,.026,1.56)
  dirty=true;return
 }
 let k=a.k
 if(k==='pawn')q.action={k:'go',i:Math.abs(dx)>Math.abs(dy)?dx>0?1:3:dy>0?2:0}
 else if(k==='drum'||k==='dial')q.action={...a,n:dy>0?-1:1}
 else q.action=a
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
  if(!look&&!op)drag(x,y)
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
 if(e.type!=='pointerup'||paused||op||look)return
 if(!q.drag&&!q.pan){hush();tap(q.x,q.y,q.alt)}
 else if(q.drag&&q.action)act(q.action)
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
 if(paused){pauseStart=clock();pen=null;pointers.clear();hush();dirty=true}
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
$('gallery').onclick=()=>{pause();let prev=structuredClone(s);prev.final=0;prev.lamp=1;op={prev,a:{k:'hang',i:0},span:2600,start:clock()};aim('lamp',1500)}
$('restart').onclick=restart
window.addEventListener('keydown',e=>{
 let k=e.key.toLowerCase()
 if(k==='enter'&&intro){e.preventDefault();begin();return}
 if(intro)return
 if(k==='escape'){if(ending)stopFilm();else if(tips)hush();else pause();return}
 if(paused||ending||op&&op.a.k!=='go'||e.ctrlKey||e.metaKey)return
 if(k==='h')return hint(tips>0&&tips<3)
 if(k==='f'){hidden=!hidden;hud();return}
 if(k==='z')return undo()
 if(k===' '||k==='backspace'){e.preventDefault();back();return}
 if(k==='+'||k==='=')zoom(.87)
 if(k==='-')zoom(1.15)
 let dir={w:0,d:1,s:2,a:3}[k]
 if(dir!==undefined&&(focus==='front'||focus==='town')){act({k:'go',i:dir});return}
 if(k.startsWith('arrow')&&(focus==='front'||focus==='town')&&R.walking(s)){e.preventDefault();act({k:'go',i:['arrowup','arrowright','arrowdown','arrowleft'].indexOf(k)});return}
 if(k==='arrowup')aim(s.lid?'field':'top')
 if(k==='arrowdown')aim('free')
 if(k==='arrowleft'||k==='arrowright')turnSide(k==='arrowleft'?-1:1)
})
window.onresize=()=>{
 if(!view)return
 pointers.clear();pen=null
 resize();dirty=true
 if(!ending)aim(focus,0,view.a)
}
window.addEventListener('pagehide',bookmark)
document.onvisibilitychange=()=>{
 if(document.hidden){pointers.clear();pen=null;bookmark()}
 audioVisibility(document.hidden)
}
// The field reads true only from the scarecrow's vantage
function vantage(){
 let v=look?.to&&!look?view:view
 let on=s.lid&&!op&&!ending&&Math.abs(spin(v.a,eye.a))<.075&&Math.abs(v.h-eye.h)<.07
 if(on!==seen){seen=on;shine(on?1:0);paint=true;if(on)fx('vision')}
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
   let k=op.span?clamp((ms-op.start)/op.span,0,1):1
   if(k===1)complete()
   else{
    pose(s,op.prev,k,op.a,op.span)
    if(op.a.k==='play'){
     let {col}=playback(op.prev,k,op.span)
     if(col!==op.col){op.col=col;if(col>=0)pluck(op.prev.tape[col],0,1)}
    }
   }
   fresh=true
  }
  if(ending){movie(ms);fresh=true}
  if(!intro)shore(!!ending||op?.a.k==='play',!!s.final)
  if(!intro)vantage()
 }
 main.setAttribute('aria-busy',op||look?'true':'false')
 if(fresh||paint){
  let fin=s.final&&!intro?(op?.a.k==='hang'?smooth(clamp((ms-op.start)/op.span,0,1)):ending?smooth(clamp((ms-ending)/5330,0,1)):1):0
  view.ending=fin
  let lightUp=op?.a.k==='go'&&s.lit&&!op.prev.lit?smooth(clamp((ms-op.start)/op.span,0,1)):1
  view.flame=glow(s)*lightUp*(1+1.6*fin)*(1+.06*Math.sin(ms*.011)+.04*Math.sin(ms*.027))
  render(view,ms,fresh);marker()
  bookmark();dirty=paint=false
 }else if(!paused&&ms-last>48){air(ms);if(s.lit){paint=true}}
 else return
 last=ms
}
function loop(t){
 if(!(DEBUG&&window.manual))draw(t)
 requestAnimationFrame(loop)
}
function stateAt(state,name){
 s=structuredClone(state);intro=false;paused=false;op=look=pen=null;ending=0;history=[]
 embers(0);hidden=false;$('title').hidden=true;$('menu').hidden=true;$('end').classList.remove('open')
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
 if(read('session')?.v===1)$('start').textContent='Continue'
 view=shot('title',s)
 pose(s);draw(clock(),true)
 $('start').disabled=false;$('veil').style.opacity=0;setTimeout(()=>$('veil').hidden=true,1034)
 if(DEBUG)window.test={
  R,P,T,cam,opts,draw,hit,act,tap,pose,aim,guide,project,stateAt,settle,realTarget,xy,identify,focusFor,shot,
  get s(){return s},get focus(){return focus},get view(){return view},set view(v){view=v;dirty=true},get op(){return op},get seen(){return seen},
  get list(){return targets(s,focus)},get hint(){return guide(s,focus,2)},get moving(){return !!look||!!op},
  at(k,i=0,n=1){return xy(realTarget({k,i,n}))}
 }
 requestAnimationFrame(loop)
}
load().catch(e=>{console.error(e);$('status').textContent='Ember needs WebGL 2. Please open in Chrome, Edge or Safari.'})
