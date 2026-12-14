const go=async (fn,arg)=>page.evaluate(fn,arg)
await go(()=>{window.skip=true;window.manual=true;document.querySelector('#start').click();test.settle()})
let flush=()=>go(()=>test.settle()),get=()=>go(()=>test.s)
let invoke=async (func)=>{let a=await func();await flush();return a}
let aim=f=>go(f=>{test.aim(f,0);test.settle()},f)
async function at(name,i,x=0,y=0){
 let [px,py,h]=await go(([n,i,x,y])=>{
  let v=test.at(n,i??undefined,x,y),h=test.hit(test.s,test.focus,...v)
  return [...v,h&&[h.name,h.i]]
 },[name,i,x,y])
 if(!h||h[0]!==name||i!=null&&h[1]!==i)throw Error([name,i,' missed ',px,py,' hit ',h])
 return [px,py]
}
async function click(n,i,x,y){
 let pt=await at(n,i,x,y)
 await page.mouse.click(...pt)
 await flush()
}
async function drag(n,i,x,y,dx=0,dy=0){
 let [a,b]=await at(n,i,dx,dy)
 await page.mouse.move(a,b);await page.mouse.down();await page.mouse.move(a+x,b+y,{steps:5});await page.mouse.up();await flush()
}
async function item(i){await page.locator('#items [title="'+i+'"]').click({timeout:1150});await flush()}
let stage=async v=>{
 let t=await go(()=>test.R.stage(test.s))
 if(t!==v)throw Error(v+' got '+t+JSON.stringify(await get()))
 console.log('ok',t)
}
async function watch(name){
 await go(name=>{(window.saves||={})[name]=structuredClone(test.s)},name)
 if(!process.env.PICS?.split(',').includes(name))return
 await go(()=>{window.skip=false;test.settle()})
 await shot('scene'+name)
 await go(()=>window.skip=true)
}
await aim('tide')
await watch('Tide')
for(let i=0;i<22;i++){
 let n=await go(()=>test.R.planTide(test.s)[0])
 if(n==null)break
 if(n)await click('bar',n);else await click('sail')
}
await stage('drawer')
await click('pull')
await watch('Tools')
await click('get',0);await click('get',1)
await stage('carp')
await aim('rear')
await item('Polarising glass')
for(let j of [0,1])for(let i=0;i<6+j;i++)await click('dot',10*j+i)
await stage('bolt')
await watch('Bolt')
for(let i=0;i<20;i++){
 let a=await go(()=>{
  const s=test.s,r=test.R,plan=r.planBlocks(s.blocks)
  if(!plan.length)return
  let [i,n]=plan[0],v=s.blocks[i],p=test.project('rear',...r.center(i,n),.264),q=test.project('rear',...r.center(i,v),.264)
  return [i,p[0]-q[0],p[1]-q[1]]
 })
 if(!a)break
 await drag('block',...a)
}
await stage('locks')
await aim('left');await click('ring',0)
for(let i=0;i<3;i++){
 let k=await go(i=>test.R.mod(-test.s.ring[i],8),i)
 for(let j=0;j<k;j++)await click('ring',i)
}
await click('pin',-1)
await aim('right');await click('fish',0)
await watch('Fish')
await click('fish',2);await click('undo')
for(let i of await go(()=>test.R.planFish(test.s.shoal)))await click('fish',i)
await click('pin',1)
await stage('sight')
await watch('Sight')
for(let i of [1,0,2]){
 for(let k=0;k<4;k++){
  let [x,y,v]=await go(i=>[...test.project('pole'+i,0,0,.018),test.s.fix&(1<<i)],i)
  if(v)break
  let a=page.viewportSize()
  await page.mouse.move(a.width/2,a.height/2);await page.mouse.down();await page.mouse.move(Math.max(58,Math.min(a.width-58,a.width-x)),Math.max(34,Math.min(a.height-34,a.height-y)),{steps:5});await page.mouse.up();await flush()
 }
}
await stage('drive')
await aim('right')
await item('Winding key');await click('drive',1)
await watch('Wind')
for(let j=0;j<4;j++)await click('handle',1)
await stage('junk')
await aim('tide')
await click('sail')
await stage('map')
await item('Red junk');await click('isle',4)
await watch('Sea')
for(let i=0;i<24;i++){
 let a=await go(()=>{
  if(test.R.moored(test.s))return
  let [j,u]=test.R.planMap(test.s)[0]
  return [j,test.R.mod(u-test.s.angles[j],4)]
 })
 if(!a)break
 let [j,u]=a
 if(u)await click('isle',j,.592)
 else await click('isle',j)
}
await stage('split')
await watch('Lamps')
await click('bail',0);await click('bail',1)
await stage('stars')
await watch('Stars')
await click('crescent')
await item('Polarising glass')
await watch('Atlas')
await page.click('#back');await flush()
for(let i=0;i<4;i++)for(let j=0;j<(await go(i=>test.R.directions[i],i));j++)await click('star',i)
await stage('reed')
await click('reed')
await watch('Reed')
await stage('jack')
await click('lift')
for(let j=0;j<4;j++)await click('handle',1)
await stage('end')
await watch('End')
require('fs').writeFileSync('saves.json',JSON.stringify(await go(()=>window.saves)))
