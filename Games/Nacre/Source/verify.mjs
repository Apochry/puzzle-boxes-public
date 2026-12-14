import * as R from './logic.mjs'
import assert from 'node:assert/strict'
function enumerate(label,init,win,successors,solver){
 const key=s=>JSON.stringify(s),seen=new Map([[key(init),init]]),solved=new Set(),back=new Map(),edge=(i,j)=>{if(!back.has(j))back.set(j,new Set());back.get(j).add(i)}
 for(let [k,s] of seen.entries()){
  if(win(s)){solved.add(k);continue}
  for(let t of successors(s)){
   let u=key(t);if(!seen.has(u))seen.set(u,t)
   edge(k,u)
  }
 }
 assert(solved.size>0)
 let terminals=solved.size
 for(let s of solved)for(let parent of back.get(s)||[])solved.add(parent)
 assert.equal(solved.size,seen.size)
 if(solver)for(let s of seen.values()){
  let p=solver(s)
  assert(p!==null)
  if(!win(s))assert(p.length)
 }
 console.log(label,seen.size,'reachable states',terminals,'goal states. All recoverable.')
}
let s=R.begin()
enumerate('counterweights',[0,...s.tide],v=>v[0]===7,function*([i,...t]){
 for(let j=1;j<7;j++){
  for(let k of [-3,-1,1,3,null]){
   let a=R.bar(t,j,k)
   assert(a.every(x=>x>=0&&x<4&&Number.isInteger(x)))
   assert.equal(a[j]+a[R.pair[j]],t[j]+t[R.pair[j]])
   yield [i,...a]
  }
 }
 if(i>0&&t[i]===t[i-1])yield [i-1,...t]
 if(t[i]===t[i+1])yield [i+1,...t]
},([ship,...tide])=>R.planTide({ship,tide}))
function check(p){
 let occupied=new Set()
 p.forEach((n,i)=>{
  let [axis,r,len]=R.pieces[i]
  for(let j=n;j<n+len;j++){
   let [x,y]=axis?[r,j]:[j,r]
   assert(x>=0&&x<6&&y>=0&&y<5)
   assert(!occupied.has(x+6*y));occupied.add(x+6*y)
  }
 })
}
enumerate('lock',s.blocks,v=>v[0]===4,function*(v){
 check(v)
 for(let i=0;i<v.length;i++){
  let [l,h]=R.reach(v,i)
  for(let j=l;j<=h;j++)if(j!==v[i]){
   let q=R.next(v,i,j);check(q);yield q
  }
 }
},R.planBlocks)
enumerate('portage',[4,0,0],([i,d,l])=>i===7&&l===15,function*([i,d,l]){
 for(let j=0;j<8;j++)for(let q=0;q<4;q++){
  let a=R.next(R.next(s.angles,i,d),j,q)
  if(!R.connected(i,j,a))continue
  assert(Math.abs(i-j)===4||((i>>2)===(j>>2)&&Math.abs(i-j)===1))
  assert(R.connected(j,i,a))
  yield [j,q,l|R.flame(j)]
 }
},([i,d,l])=>R.planMap({angles:R.next(s.angles,i,d),lamps:l,harbor:i}))
let fishStates=0,dead=0
function runFish(v,stack){
 fishStates++
 let plan=R.planFish(v)
 if(!plan){
  dead++
  assert(stack.length);assert(stack.some(v=>R.planFish(v)))
 }
 if(R.crossed({shoal:v})){assert(stack.length===15);return}
 for(let i=0;i<6;i++){
  let dest=R.swim(v,i)
  if(dest<0)continue
  let q=R.next(v,i,dest)
  assert(new Set(q).size===6)
  runFish(q,[...stack,v])
 }
}
runFish(s.shoal,[])
console.log(fishStates,'fish histories and',dead,'states requiring backtracking. Rewind available in all.')
for(let i=0;i<6000;i++){
 let a=Array.from({length:8},()=>Math.floor(4*Math.random()))
 let harbor=4,lamps=0
 a[4]=0
 for(let j=0;j<12;j++){
  let p=R.planMap({harbor,angles:a,lamps})
  assert(p)
  if(!p.length)break
  let [n,q]=p[0];a[n]=q
  assert(R.connected(harbor,n,a))
  harbor=n;lamps|=R.flame(n)
 }
 assert(harbor===7&&lamps===15)
}
console.log('6,000 randomly rotated charts completed with the route solver.')

