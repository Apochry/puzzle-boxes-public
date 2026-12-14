let variant=process.argv[3]||'new'
await page.locator('#start').click()
await page.waitForTimeout(1390)
await page.keyboard.press('f')
for(let [i,a] of [.01,.66,1.016].entries()){
 let v={a,h:.022,y:1.59,z:2.98,size:2.433,shift:0,rise:0}
 await page.evaluate(v=>test.see(v),v);await shot(variant+i)
}
await page.evaluate(()=>test.see({a:.75,h:.025,y:1.023,z:3.05,size:1.03}))
await shot(variant+'close')
