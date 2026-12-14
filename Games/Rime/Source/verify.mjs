import assert from 'node:assert/strict'
import * as R from './logic.mjs'
import * as S from './solve.mjs'
import route from './path.json' with {type:'json'}
const start=k=>structuredClone(route[route.findIndex(v=>v.a.k===k)-1].s)
function step(s,k,i=0,n=1){const v=R.act(s,{k,i,n});assert(v,k);return v}
function pursue(s,stop){
 for(let i=0;i<300&&!stop(s);i++){
  const a=S.plan(s)
  assert(a,R.stage(s))
  s=step(s,a.k,a.i,a.n)
 }
 assert(stop(s))
 return s
}
// Both faces may be solved first, and the two sheets fit in either order.
let t=step(start('wing'),'wing',1)
t=pursue(t,v=>v.hand.includes(1))
t=step(t,'dock',1)
t=pursue(t,v=>v.plates.includes(0))
assert.deepEqual(t.plates,[1,0])
assert(pursue(t,v=>v.final).final)
t=start('dock');t=step(step(t,'dock',1),'dock',0)
assert(pursue(t,v=>v.final).final)
// Optional routes, detours, resets, the same loop in either direction.
t=start('sew')
let reverse=[...R.lace.path.slice(1)].reverse()
for(let i of reverse.slice(0,7))t=step(t,'sew',i)
assert(R.loop(pursue(t,v=>R.loop(v.thread)).thread))
assert.deepEqual(step(t,'unwind').thread,[0])
t=start('press')
for(let pair of R.seeds)t=step(t,'press',pair[1])
assert(R.collected(t)&&!R.planted(t))
assert(pursue(t,v=>v.final).final)
assert.equal(S.trains().length,1)
for(let [right,wrong] of R.seeds){
 let inside=i=>R.lace.path.reduce((n,p,j)=>{
  let q=R.lace.path[(j+1)%R.lace.path.length]
  return n^+(Math.abs(p-q)===8&&Math.floor(Math.min(p,q)/8)===Math.floor(i/7)&&p%8<=i%7)
 },0)
 assert(inside(right)&&!inside(wrong))
}
// Treat the puzzle logic as a graph. Test every reachable state for a route to the goal.
function graph(name,src,dst,edges,allowReset=false){
 let q=[src],seen=new Set([src.join()]),rev=new Map()
 for(let x of q)for(let y of edges(x)){
  let k=y.join()
  if(!seen.has(k)){seen.add(k);q.push(y)}
  if(!rev.has(k))rev.set(k,[])
  rev.get(k).push(x.join())
 }
 let good=new Set([dst.join()])
 for(let k of good)for(let j of rev.get(k)||[])good.add(j)
 assert(good.has(src.join()),name)
 if(!allowReset)assert.equal(good.size,seen.size,name)
 console.log(name,seen.size,'states,',seen.size-good.size,'may need reset')
}
for(let second of [false,true])graph('clock',second?[0,0,0]:R.begin().time,second?R.hours:[0,0,0],s=>[0,1,2].map(i=>R.clock(s,i,1,second)))
for(let i=0;i<2;i++)graph('twin',R.art.ports[i],R.art.ports[i+1],s=>[0,1,2,3].map(i=>R.maze(s,i)),true)
graph('ice',R.art.ice,R.art.goals,s=>[0,1,2,3].map(i=>R.drift(s,i)),true)
graph('garden',R.begin().buds,R.finalTree,s=>[0,1,2].map(i=>R.graft(s,i)))
assert.equal(R.art.trees.filter((x,i)=>!R.unique(R.art.trees,i%8)).length,0)
R.art.sights.forEach((n,i)=>{if(n)assert.equal(R.sight(R.art.trees,i),n)})
console.log('Detours and recovery passed')
