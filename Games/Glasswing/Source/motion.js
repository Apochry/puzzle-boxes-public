const testSong=(await import('./rules.js')).song
let base={pin:1,free:1,bloom:[0,1,2,3],dogs:[1,1,1,1]}
let open={...base,crown:1,collar:1,posts:[1,1,1,1],doors:[1,1,1,1],wound:[1,1,1,1]}
await page.waitForTimeout(1330)
await page.locator('#start').click()
await page.waitForTimeout(1100)
await page.keyboard.press('f')
await page.evaluate(s=>{
 test.load(s);test.side(3);test.settle()
},open)
await shot('Carillon')
await page.evaluate(()=>test.see({a:-1.16,h:.21,y:2.404,z:1.794,size:3.742}))
await shot('Carillon angle')
let count=await page.evaluate(({testSong,base,open})=>{
 let {P,load,hit,tap,p,info,s,settle,side,top,sample,see}=test
 let assert=(v,t)=>{if(!v)throw Error(t)}
 window.skip=true
 let cnt=0
 function press(n,...v){
  let h=hit(...p(n,...v))
  assert(h?.names.includes(n),'miss '+n);tap(h)
 }
 function testMotion(){
  let ends=[-.776,.776]
  let prior=P.drum.rotation.z
  for(let t=0;t<=512;t++){
   sample(t/512)
   for(let end of ends){
    let vec=P.drum.position.clone().set(0,0,end)
    P.panel3.worldToLocal(P.drum.localToWorld(vec))
    assert(Math.hypot(vec.x-end,vec.y-.906,vec.z-.454)<1e-6,'drum axis drift')
   }
   assert(Math.abs(P.drum.rotation.z-prior)<.18,'angle jump')
   prior=P.drum.rotation.z
   cnt++
  }
  settle()
  assert(info().ready,'phrase not ready')
 }
 load(open);side(3);settle()
 for(let k=0;k<3;k++){
  if(k===0)press('music',0,0,.15)
  else assert(info().ready,'automatic advance')
  if(info().clip)testMotion()
  press('reed'+((testSong[k][0]+1)%5),0,-.35,.08);settle()
  assert(!info().ready&&s().round===k,'miss reset')
  press('music',0,0,.15);testMotion()
  press('music',0,0,.15);testMotion()
  for(let i of testSong[k]){press('reed'+i,0,-.43,.07);settle()}
 }
 assert(s().done[3],'did not complete')
 load(base);top(5.1);settle()
 let names=['panel0','panel1','panel2','panel3','canopy','chassis','shell','flower']
 const record=()=>names.map(n=>{let o=P[n];for(let x=o;x;x=x.parent)assert(x.visible,'hidden '+n);return o.matrixWorld.toArray()})
 let prior=JSON.stringify(record())
 press('lock',0,0,.185)
 for(let j=0;j<=40;j++){
  sample(j/40);assert(JSON.stringify(record())===prior,'assembly changed')
 }
 settle()
 assert(JSON.stringify(record())===prior,'assembly shifted')
 return cnt
},{testSong,base,open})
console.log('Playback and repeat samples checked',count)
console.log('Inner visibility and pose continuous through opening')
await page.reload();await page.waitForFunction(()=>window.test!=null)
await page.waitForTimeout(1289)
await page.locator('#start').click()
await page.waitForTimeout(828)
await page.evaluate(s=>{test.load({...s,round:1});test.side(3);test.settle()},open)
await page.mouse.click(...await page.evaluate(()=>test.p('music',0,0,.141)))
await page.waitForTimeout(1390)
await shot('Playing')
await page.waitForFunction(()=>test.info().ready)
console.log('Real-time playback completed')
