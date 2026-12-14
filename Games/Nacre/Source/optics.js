let state={...require('./saves.json').Bolt,boat:true,dots:[0,0]}
const assert=require('node:assert/strict')
await page.waitForSelector('#veil',{state:'hidden'})
await page.evaluate(s=>{test.stateAt(s,'rear')},state)
for(let [i,label] of ['Polarising glass','Winding key','Red junk'].entries()){
 let el=page.locator('#items [title="'+label+'"]')
 let p=await el.boundingBox()
 await page.mouse.move(p.x+15,p.y+15);await page.mouse.down()
 await page.waitForSelector('#caption',{state:'visible',timeout:5000})
 await page.mouse.up();await page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve))))
 await shot('face'+i)
 await page.mouse.move(296,300);await page.mouse.down();await page.mouse.move(811,309,{steps:5});await page.mouse.up()
 await shot('flip'+i)
 await page.keyboard.press('Escape')
 assert(await el.isVisible());assert.deepEqual(await page.evaluate(()=>test.s),state)
}
await page.locator('#items button').first().click()
await page.mouse.move(378,316)
await shot('refraction')
