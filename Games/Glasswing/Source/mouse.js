// Full browser playthrough. Uses projection only to locate the 3D objects onscreen.
const fs=require('fs')
const {order,tips,code,song,mazeHelp,goal,geared,fresh,hook,gap}=await import('./rules.js')
let events=[],section=0
const H=Math.PI/2
let persist=()=>fs.writeFileSync('events.json',JSON.stringify(events))
async function ready(){
 await page.waitForFunction(()=>{let {info,view,aim}=test;return !info().clip&&Object.keys(aim()).every(k=>Math.abs(view()[k]-aim()[k])<.0007)},null,{timeout:36000})
}
async function read(){return page.evaluate(()=>({s:test.s(),a:test.aim(),...test.info()}))}
async function check(n,field){
 if(!(await page.evaluate(field)))throw Error('Failed checkpoint '+n)
 fs.writeFileSync('run'+n+'.json',JSON.stringify(await read()));section=n;events.push(['ok',n]);persist();console.log('Input checkpoint '+n)
}
async function key(k,count=1){
 for(let i=0;i<count;i++){await page.keyboard.press(k);events.push(['key',k])}
 await ready()
}
async function button(k){
 await page.locator('#'+k).click();events.push(['ui',k]);await ready()
}
async function locator(n,x,y,z){
 return await page.evaluate(([n,x,y,z])=>{
  let [u,v]=test.p(n,x,y,z),h=test.hit(u,v)
  let ins=h?.names.includes(n)
  return [Math.round(u),Math.round(v),ins&&u>0&&u<innerWidth&&v>0&&v<innerHeight,h?.k]
 },[n,x,y,z])
}
async function press(n,x=0,y=0,z=0,t=0){
 let [u,v,b,k]=await locator(n,x,y,z)
 if(!b)throw Error('Target obstruction in '+section+' '+n+' '+k+' '+u+' '+v)
 if(t){
  let [w,h]=await page.evaluate(()=>test.p('collar',0,0,.316))
  let a=t*Math.PI/6,q=Math.round(w+(u-w)*Math.cos(a)+(v-h)*Math.sin(a)),r=Math.round(h+(v-h)*Math.cos(a)-(u-w)*Math.sin(a))
  await page.mouse.move(u,v);await page.mouse.down();await page.mouse.move(q,r,{steps:4});await page.mouse.up()
  events.push(['drag',u,v,q,r])
 }else{
  await page.mouse.click(u,v);events.push(['click',u,v])
 }
 await ready()
}
async function aim(i){
 let {a}=await read(),k=(i-Math.round(a.a/H)%4+8)%4
 if(k)await key(k===3?'ArrowLeft':'ArrowRight',k===3?1:k)
}
async function back(){await key('Space')}
try{
 await button('start')
 await press('fork',0,.603,.027)
 await press('lock',0,0,.181)
 await check(1,()=>test.s().free)
 await back()
 for(let i of order){
  await aim(i)
  await press('button'+i,0,0,.144)
 }
 for(let i=0;i<4;i++)await press('dog'+i,0,.25,.36)
 await press('lock',0,0,.18)
 await check(2,()=>test.s().crown)
 for(let j=0;j<4;j++){
  for(let k=0;k<3;k++){
   let rot=(await read()).s.rot,n=0
   while(!gap(rot,j,k)){rot=geared(rot,k,1);n++}
   if(n){
    let r=[2.107,1.642,1.177][k]
    await press('ring'+k,r*Math.sin(Math.PI/12),r*Math.cos(Math.PI/12),.325,n>6?n-12:n)
   }
  }
  await press('bolt'+j,0,-2.654,.346)
  if(!(await read()).s.bolts[j])throw Error('blocked bolt')
 }
 await press('hub',0,0,.13)
 await check(3,()=>test.s().collar)
 for(let j=0;j<4;j++){
  if(j)await key('ArrowRight')
  await press('button'+j,0,0,.122)
  await press('post'+j,0,0,1.56)
  await press('boot'+j,0,0,-.14)
  await button('back')
 }
 await check(4,()=>test.s().boots.every(Boolean)&&test.s().doors.every(Boolean))
 await key('ArrowUp',3)
 await press('grille',.232,0,.041)
 await back()
 await back()
 for(let j=0;j<4;j++){
  await aim(j)
  await button('itempost'+tips.indexOf(j))
  await press('panel'+j,.99,1.608,.211)
  if(!(await read()).s.wound[j])throw Error('Key')
  if(j===0){
   let tree=(await read()).s.tree
   for(let i=0;i<16;i++)for(let t=tree[i];t>0&&t<4;t++)await press('sap'+i,0,0,.051)
  }
  if(j===1){
   for(let [i,v] of [-3,1,3,-2].entries()){
    if((await read()).s.bugs[i]===v)continue
    await press('bug'+i,0,-.31,.074);await press('peg'+hook.indexOf(v),0,0,.151)
   }
  }
  if(j===2){
   await button('itemgrille');await press('panel2',0,1.764,.254)
   for(let i=0;i<3;i++){
    let k=(code[i]+6-(await read()).s.dial[i])%6
    while(k--)await press('dial'+i,0,0,0)
   }
  }
  if(j===3){
   await press('music',0,0,.15)
   for(let phrase of song)for(let i of phrase)await press('reed'+i,0,-.424,.065)
  }
  if(!(await read()).s.done[j])throw Error('Instrument')
  await press('hold'+j,0,0,.171)
  await press('cog'+j,.041,0,.05)
  await back();await back()
  await check(j+5,()=>test.s().gears.includes(-1))
 }
 await key('ArrowUp',3)
 await press('canopy',0,1.31,3.963)
 for(let i of [2,1,3,0]){
  await button('itemcog'+i)
  await press('stud'+[4,3,2,1][i],0,0,.108)
 }
 await press('fixed0',0,0,.091)
 await press('canopy',0,1.31,3.963)
 await check(9,()=>test.s().frame)
 for(let i=0;i!==goal;){
  let v=mazeHelp(i),d=v-i
  if(Math.abs(d)===11)d=-Math.sign(d)
  await key(d===12?'ArrowDown':d===-12?'ArrowUp':d===1?'ArrowRight':'ArrowLeft')
  i=v
 }
 await press('runner',0,0,.103)
 await press('shell',0,-1.233,2.411)
 await check(10,()=>test.s().skin)
 await button('itemfork')
 await press('bud',0,0,.113)
 await key('ArrowUp',3)
 for(let k of [0,2,4,6,1,3,5,7]){
  await press('jewel'+k,0,0,.066)
 }
 await check(11,()=>test.s().win)
 console.log('Mouse playthrough succeeded')
} catch(e){
 console.log(e.message,await page.evaluate(()=>test.info().clip))
 await shot('problem')
 persist()
 throw e
}
