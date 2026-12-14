const {chromium}=require('playwright-core'),assert=require('node:assert/strict'),path=require('path')
;(async()=>{
 const b=await chromium.launch({channel:'msedge',headless:true,args:['--enable-unsafe-swiftshader']})
 try{
 const p=await b.newPage(),errors=[]
 p.on('pageerror',e=>errors.push(e.message.slice(0,100)))
 p.on('response',r=>{if(r.status()>=400)errors.push(r.status()+' '+r.url())})
 const url='http://127.0.0.1:8075/'
 await p.goto(url,{timeout:9500})
 for(let [width,height] of [[393,852],[1440,880],[844,390],[1152,720]]){
  await p.setViewportSize({width,height})
  await p.evaluate(()=>document.fonts.ready)
  await p.screenshot({path:'boxes'+width+'.jpg',quality:90})
 }
 if(process.argv.includes('short'))return
 for(let name of ['rime','nacre','glasswing','vesper']){
  const sel='[href="?box='+name+'"]'
  await p.click(sel)
  await p.locator('#veil').waitFor({state:'hidden',timeout:50000})
  await p.locator('#pause').waitFor({timeout:10000})
  await p.waitForTimeout(1600)
  if(name==='rime'){
   await p.mouse.click(559,515)
   await p.waitForTimeout(1300)
   assert(await p.locator('#back').isVisible())
   await p.mouse.click(650,360);await p.waitForTimeout(750)
   assert.notDeepEqual(await p.evaluate(()=>JSON.parse(localStorage.getItem('rime.alpine.session')).time),[9,5,3])
  }
  await p.click('#pause')
  await p.locator('#prefs .choose').click()
  await p.waitForSelector(sel)
  console.log(name,await p.locator(sel+' .enter').textContent())
  assert.equal(await p.locator(sel+' .enter').textContent(),'Continue')
 }
 await p.goto(url+'?box=rime')
 await p.locator('#veil').waitFor({state:'hidden'})
 assert.equal(await p.locator('#start').textContent(),'Continue')
 await p.click('#start')
 await p.waitForTimeout(1550)
 assert(await p.locator('#back').isVisible())
 assert.deepEqual(errors,[])
 console.log('Reopened Rime save via direct URL.')
 }finally{await b.close()}
})().catch(e=>{console.log(e.message.slice(0,290));process.exitCode=1})
