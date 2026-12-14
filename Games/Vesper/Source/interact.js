const {states,actions}=require('./sequence.json')
const assert=require('node:assert/strict')
await page.waitForSelector('#veil',{state:'hidden'})
const stateAt=async(k,f)=>page.evaluate(([s,f])=>{window.manual=true;window.skip=true;test.stateAt(s,f)},[states[k],f])
let settle=()=>page.evaluate(()=>{test.settle();return test.s})
let aim=(name,i,n)=>page.evaluate(args=>test.at(...args),[name,i,n])
let plus=async (t)=>page.evaluate(t=>{test.draw(test.op.start+t*test.op.span,true)},t)
let drag=async (start,points)=>{
 await page.mouse.move(...start)
 await page.mouse.down()
 for(let p of points)await page.mouse.move(...p)
 await page.mouse.up()
 return await settle()
}
await stateAt('loom','loom')
let pins=actions.filter(a=>a.name==='pin')
let pts=await page.evaluate(list=>[0,...list].map(i=>test.at('pin',i)),pins.map(a=>a.i))
assert.equal((await drag(pts[0],pts.slice(1))).thread.length,28)
console.log("Full freehand trace")
for(let [state,part,axis,i,delta] of [['westTop','key-1','ward',0,8],['score','drum1','drum',1,12]]){
 await stateAt(state)
 let start=await aim(axis,i),center=await page.evaluate(part=>test.project(part,0,0,.11),part)
 let points=Array.from({length:10},(_,i)=>{let f=-Math.PI*2/delta*(i+1)/10;return [center[0]+Math.cos(f)*(start[0]-center[0]),center[1]+Math.sin(f)*(start[0]-center[0])]})
 let s=await drag(start,points)
 assert.equal(axis==='drum'?s.drum[i]:s.ward[0][i],delta-1)
 console.log("Dial drag",axis)
}
await stateAt('balance')
let mass=await aim('mass',3),hook=await aim('hook',4)
let s=await drag(mass,[hook])
assert.equal(s.mass[3],4)
await page.keyboard.press('z')
assert.deepEqual((await settle()).mass,states.balance.mass)
console.log("Drag & undo")
await stateAt('dice','dice')
await page.mouse.click(...await aim('cube',0));await settle()
assert.equal(await page.evaluate(()=>test.focus),'oblique')
for(let i of [1,2,3]){
 await page.mouse.click(...await aim('roll',i));await plus(.35);assert.deepEqual(await settle(),states.dice)
}
console.log("Inspect, resistance")
await stateAt('westTop')
for(let t of actions.filter(a=>a.name==='ward'&&a.i<3)){
 await page.evaluate(a=>test.act(a),t)
 if(await page.evaluate(()=>test.s.opened[0])){
  await page.evaluate(()=>window.skip=false)
  await plus(.741);await shot('halfway')
 }
 await settle()
}
console.log('Tambour complete')
