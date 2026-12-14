const {chromium}=require('playwright-core'),fs=require('fs'),path=require('path'),route=require('./path.json')
let args=process.argv.slice(2),portrait=args.includes('phone'),wide=args.includes('wide')
;(async()=>{
let b=await chromium.launch({channel:'msedge',headless:true,args:['--enable-unsafe-swiftshader']})
try{
let page=await b.newPage({viewport:portrait?{width:399,height:844}:wide?{width:1800,height:1130}:{width:1100,height:778}})
page.on('pageerror',e=>console.log('error',e.message.slice(0,250)))
page.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,180))})
await page.goto(require('url').pathToFileURL(path.resolve('Rime.html')).href)
await page.waitForFunction(()=>window.test,null,{timeout:20000})
await page.evaluate(()=>{window.manual=true;document.getElementById('veil').hidden=true})
let file=n=>(portrait?'mob':wide?'large':'qa')+n+'.jpg',snap=n=>page.screenshot({path:file(n),quality:94})
for(let arg of args){
 if(arg==='phone'||arg==='wide')continue
 if(arg==='title'){await snap(arg);continue}
 if(arg.startsWith('film')){
   await page.evaluate(([row,t])=>{
    window.skip=true;test.stateAt(row,'front');test.act({k:'boss',i:0,n:1});test.settle()
    window.skip=false;test.draw(performance.now()+t,true)
   },[route.at(-2).s,+arg.slice(4)])
   await snap(arg);continue
 }
 if(arg.startsWith('motion')){
   let [j,u]=arg.slice(6).split('_')
   await page.evaluate(([row,a,t])=>{window.skip=true;test.stateAt(row);test.act(a);window.skip=false;test.draw(test.op.start+test.op.span*t,true)},[route[j-1].s,route[j].a,+u/100])
   await snap(arg);continue
 }
 if(arg==='interact'){
  await page.evaluate(()=>{window.skip=true;test.stateAt(test.R.begin(),'front')})
  const settle=()=>page.evaluate(()=>test.settle())
  const verify=async query=>{if(!await page.evaluate(query))throw Error('failed '+query)}
  const act=async(k,i)=>{let pt=await page.evaluate(([k,i])=>test.at(k,i),[k,i]);await page.mouse.click(...pt);await settle()}
  await page.mouse.click(155,310);await settle()
  await verify(()=>test.focus==='front'&&!test.moving)
  await page.keyboard.down('Alt');await act('dial',0);await page.keyboard.up('Alt')
  await verify(()=>test.s.time[0]===8)
  await page.keyboard.press('z');await settle()
  await verify(()=>test.s.time[0]===9)
  await page.mouse.click(6,page.viewportSize().height/2);await settle()
  await verify(()=>test.focus==='west')
  await page.keyboard.press('Space');await settle()
  await verify(()=>test.focus==='free')
  await page.keyboard.press('Escape')
  await page.locator('#tutorial').click();await page.locator('#return').click();await page.locator('#reset').click();await page.locator('#cancel').click();await page.locator('#resume').click()
  for(let i=0;i<3;i++){await page.keyboard.press('h');await settle()}
  await verify(()=>!document.querySelector('#mark').hidden&&test.focus==='front')
  await act('dial',1)
  await verify(()=>test.s.time[1]===6)
  await page.reload();await page.waitForFunction(()=>window.test)
  await page.evaluate(()=>{window.manual=window.skip=true;document.querySelector('#start').click();test.settle()})
  await verify(()=>test.s.time[1]===6&&test.focus==='front')
  console.log('Dead click, edge, reverse, undo, menu, hints and save checks passed')
  continue
 }
 if(arg==='play'||arg==='through'){
 
  await page.evaluate(()=>{window.skip=true;test.stateAt(test.R.begin(),'free')})
  for(let [j,{a,s}] of route.entries()){
   if(arg==='through'&&await page.evaluate(()=>test.focus!==test.R.focus(test.s))){
     for(let b=0;b<3;b++){await page.keyboard.press('h');await page.evaluate(()=>test.settle())}
     await page.keyboard.press('Escape')
     if(await page.evaluate(()=>test.focus!==test.R.focus(test.s)))throw Error('missed target '+j)
   }
   let pt=await page.evaluate(a=>{
    let t=test;let dest=t.R.focus(t.s)
    if(t.focus!==dest){
      let newface=t.focus==='free'&&t.R.stage(t.s)==='clock'?'clock':''
      if(newface){let p=t.project(newface);t.tap(...p);t.settle();if(t.focus!=='front')throw Error('bad wide zoom '+t.focus)}
      else{t.aim(dest,0);t.settle()}
    }
    let {action}=t.hint
    if(action.k!==a.k||action.i!==a.i)throw Error('hint failed')
    if(!t.realTarget(a))throw Error('target missing '+t.focus+JSON.stringify(a))
    let xy=t.at(a.k,a.i),hit=t.hit(t.s,t.focus,...xy)
    if(hit?.k!==a.k||hit?.i!==a.i)throw Error('overlap '+t.focus+JSON.stringify([xy,a,hit]))
    let el=document.elementFromPoint(...xy)
    if(el?.id!=='world')throw Error('occlusion '+el?.id+' '+xy+' '+a.k)
    return xy
   },a)
   await page.mouse.click(...pt)
   let result=await page.evaluate(()=>{test.settle();return test.s})
   if(JSON.stringify(result)!==JSON.stringify(s))throw Error('click failed '+j+' '+JSON.stringify([a,pt]))
  }
  console.log('All '+route.length+' pointer actions passed')
  continue
 }
 let [n,f]=arg.split('_')
 let s=+n?route[+n-1].s:null
 let out=await page.evaluate(([s,f])=>{window.skip=false;test.stateAt(s||test.R.begin(),f);return [test.focus,test.R.stage(test.s)]},[s,f])
 console.log(n,out.join(' '));await snap(arg)
}
}finally{await b.close()}
})().catch(e=>{console.error(e.message.slice(0,500));process.exitCode=1})
