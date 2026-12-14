const fs=require('fs')
let text=fs.readFileSync('walk.js','utf8')
.replace("const go=",`const ev=[]
const save=()=>require('fs').writeFileSync('path.json',JSON.stringify(ev))
const mouse=page.mouse
const click0=mouse.click.bind(mouse)
const origMove=mouse.move.bind(mouse)
let x0,y0
mouse.click=async(x,y)=>{ev.push(['c',x,y]);return click0(x,y)}
mouse.move=async(x,y,o)=>{if(o)ev.push(['d',x0,y0,x,y]);x0=x;y0=y;return origMove(x,y,o)}
const go=`)
.replace("let aim=f=>go(f=>{test.aim(f,0);test.settle()},f)",`let aim=async f=>{
 let at=async part=>{await mouse.click(...await go(n=>test.project(n,0,0,.155),part));await flush()}
 let cur=await go(()=>test.focus)
 if(cur==='free'&&f==='tide')await at('bar1')
 if(cur==='free'&&f==='right'&&await go(()=>test.s.fix===7))await at('drive1')
 for(let i=0;i<4&&await go(()=>test.focus)!==f;i++){
   ev.push(['r']);await page.keyboard.press('ArrowRight');await flush()
 }
 if(await go(()=>test.focus)!==f)throw Error('navigate '+f)
}`)
.replace('async function item(i){',"async function item(i){ev.push(['i',i]);")
.replace("console.log('ok',t)","ev.push(['ok',t,await get()]);save();console.log('ok',t)")
fs.writeFileSync('record.js',text)

