import assert from 'node:assert/strict'
import * as R from './logic.mjs'
import {advice} from './solve.mjs'
import fs from 'node:fs'
let {states}=JSON.parse(fs.readFileSync('sequence.json','utf8'))
function audit(stage,key,nbr,pred,adviceCheck=false){
 const root=states[stage][key], code=x=>x.join('.'), parents=new Map([[code(root),[]]]), queue=[root], ends=[]
 for(let curr of queue){
  if(pred(curr)){ends.push(code(curr));continue}
  for(let t of nbr(curr)){
   if(!t)continue
   const id=code(t)
   if(!parents.has(id)){parents.set(id,[]);queue.push(t)}
   parents.get(id).push(code(curr))
  }
 }
 let win=new Set(ends)
 for(const k of win)for(const id of parents.get(k))win.add(id)
 let avoid=queue.filter(u=>!win.has(code(u)))
 console.log(stage,queue.length,'reachable',ends.length,'goals',avoid.length,'dead',avoid.slice(0,2))
 if(adviceCheck)for(const u of queue){
  if(pred(u)||!win.has(code(u)))continue
  const s={...states[stage],[key]:u}
  const t=advice(s,stage)
  assert(t&&R.step(s,t))
 }
 assert.equal(avoid.length,0)
}
audit('front','hart',u=>R.range(4).map(i=>R.walk(u,i)),hart=>R.home({hart}),true)
audit('dice','die',u=>[1,-1,5,-5].map(i=>R.roll(u,u[0]+i)),die=>R.landed({die}))
audit('mirrors','mirror',u=>R.range(12).map(i=>R.reflect(u,i)),mirror=>R.lit({mirror}),true)
audit('score','drum',u=>[1,2].map(j=>u.map((v,i)=>i===j?(v+1)%12:v)),R.aligned,true)
audit('lock','cams',u=>R.range(7).flatMap(i=>[-1,1].map(v=>R.slide(u,i,v))),R.clear,true)
states.orbits.chars=[...R.pattern(states.orbits.planets)]
audit('orbits','chars',u=>[0,1].flatMap(i=>[-1,1].map(v=>R.turn(u,i,v))),p=>p.join('')===R.sky)
for(let mask of R.range(512)){
 let state={...states.spectrum,mask:[mask%8,mask>>3&7,mask>>6]}
 if(R.panes(state.mask).join()===R.panes(R.patterns[0]).join())continue
 let count=0
 while(state.glass<2&&count++<18)state=R.step(state,advice(state))
 assert.equal(state.glass,2)
}
console.log('All groups clear')
