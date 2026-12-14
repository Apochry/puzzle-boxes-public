const {actions}=require('./sequence.json')
await page.waitForSelector('#veil',{state:'hidden'})
await page.evaluate(()=>{window.manual=true;window.skip=true})
await page.click('#start')
let settle=()=>page.evaluate(()=>test.settle())
await settle()
const peep=async()=>page.evaluate(()=>[test.R.stage(test.s),test.focus])
const touch=process.env.TOUCH==='yes', trace=[]
let click=async (x,y)=>{if(touch)await page.touchscreen.tap(x,y);else await page.mouse.click(x,y);await settle()}
let here=await page.evaluate(()=>test.project('front',1,0,.221))
await click(...here)
let order=[...actions.slice(0,18),actions[19],...actions.slice(27,33),...actions.slice(43,54),actions[18],...actions.slice(20,27),...actions.slice(33,43),actions[55],actions[54],...actions.slice(56,96),actions[97],...actions.slice(125,132),actions[96],...actions.slice(98,125),...actions.slice(132)]
let run=0
for(let a of order){
 let data=await page.evaluate(a=>{
  const s=test.s,b=test.R.step(s,a),t=test.realTarget(a)
  if(!t)return {focus:test.focus,stage:test.R.stage(s),missing:a}
  let [x,y]=test.xy(t),el=document.elementFromPoint(x,y),r=test.hit(s,test.focus,Math.floor(x),Math.floor(y))
  return {x,y,el:el?.id,r:r?.name,m:r?.i,s:b}
 },a)
 if(!data.s||data.el!=='world'||data.r!==a.name||data.m!==a.i){
  delete data.s;console.log('Issue',run,a,data,await peep());break
 }
 let alt=a.n===-1&&['mask','drum','ward'].includes(a.name)
 if(alt&&!touch)await page.keyboard.down('Alt')
 for(let k=0;k<(alt&&touch?{mask:3,drum:11,ward:7}[a.name]:1);k++)await click(data.x,data.y)
 if(alt&&!touch)await page.keyboard.up('Alt')
 trace.push({x:data.x,y:data.y,alt,s:data.s,a})
 let matches=await page.evaluate(s=>JSON.stringify(test.s)===JSON.stringify(s),data.s)
 if(!matches){console.log('Failed click',run,a,await peep());break}
 run++
}
if(!touch&&run===order.length)require('fs').writeFileSync('other-path.json',JSON.stringify({here,trace,viewport:page.viewportSize()}))
console.log('Pointer events completed:',run,await peep())
