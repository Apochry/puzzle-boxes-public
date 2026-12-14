const assert=require('node:assert/strict')
const saves=require('./saves.json')
async function drag(s,f,n,i,edge,field,axis,angle,dx,dy){
 let [a,b,c,d,base]=await page.evaluate(([s,f,n,i,edge,field,axis,angle,dx,dy])=>{
  window.skip=true;window.manual=true;test.stateAt(s,f)
  let control=test.list.find(t=>t.name===n&&t.i===i)
  let {o,x,y,z}=control
  if(n==='handle'){o='drive1';z+=.201;y=-1.216}
  let X=x+edge,Y=y
  let cur=()=>test.P[field][axis][axis==='rotation'?'z':'y']
  let p=test.project(o,X,Y,z)
  if(test.hit(s,f,...p)?.name!==n)throw Error('Miss '+n)
  return [...p,...test.project(o,X*Math.cos(angle)+Y*Math.sin(angle)+dx,Y*Math.cos(angle)-X*Math.sin(angle)+dy,z),cur()]
 },[s,f,n,i,edge,field,axis,angle,dx,dy])
 await page.mouse.move(a,b);await page.mouse.down()
 let readings=[]
 for(let k=1;k<=14;k++){
  await page.mouse.move(a+(c-a)*k/14,b+(d-b)*k/14)
  let value=await page.evaluate(([field,axis])=>{test.draw(performance.now(),true);return test.P[field][axis][axis==='rotation'?'z':'y']},[field,axis])
  readings.push(+(value-base).toFixed(3))
 }
 await page.mouse.up();await page.evaluate(()=>test.settle())
 console.log(n,readings.join(' '))
 let sign=Math.sign(readings.at(-1))
 assert(sign&&readings.every((v,k)=>k===0||sign*(v-readings[k-1])>=-.002))
}
await drag(saves.Tide,'tide','bar',1,0,'bar1','position',0,0,.37)
await drag({...saves.Tools,drawer:false},'tide','pull',0,0,'drawer','position',0,0,-.48)
await drag({...saves.Fish,ring:[5,2,7]},'crane','ring',1,.442,'feather1','rotation',Math.PI/4,0,0)
await drag(saves.Wind,'right','handle',1,0,'winder','rotation',Math.PI/2,0,0)
await drag(saves.Sea,'map','isle',1,.544,'isle1','rotation',Math.PI/2,0,0)
await drag(saves.Stars,'lower','star',1,.463,'star1','rotation',Math.PI/4,0,0)
await drag({...saves.Reed,shutter:false},'lower','reed',0,0,'reed17','position',0,0,1.6)
