import {readFileSync as read} from 'node:fs'
import assert from 'node:assert/strict'
import {tips,order,code,song,torque,hook,light,neighbors,mazeHelp,nextCell,goal,geared,gap,teeth,fits,train,fresh} from './rules.js'
const s=fresh(),unique=x=>new Set(x).size
assert.equal(unique(tips),4)
assert.equal(unique(order),4)
for(let j=0;j<4;j++){
 for(let k=0;k<3;k++){
  for(let m=0;m<12&&!gap(s.rot,j,k);m++)s.rot=geared(s.rot,k,1)
  assert(gap(s.rot,j,k))
 }
 assert([0,1,2].every(k=>gap(s.rot,j,k)))
}
assert.equal(light(Array(16).fill(0)).size,16)
assert(light(s.tree).size<16)
let count=0
for(let a of hook)for(let b of hook)for(let c of hook)for(let d of hook){
 let r=[a,b,c,d]
 if(unique(r)===4&&!torque(r))count++
}
assert(count>=4)
assert.deepEqual(song.flat(),[0,3,1,2,0,4,2,1,3,0,4,2,1])
let solutions=0
function seat(gears,n){
 if(n===5){assert.deepEqual([1,2,3,4].map(k=>teeth[gears.indexOf(k)]),train.slice(1,5));solutions++;return}
 for(let j=0;j<4;j++)if(!gears[j]&&fits(gears,j,n)){
  let a=gears.slice();a[j]=n;seat(a,n+1)
 }
}
seat([0,0,0,0],1);assert.equal(solutions,1)
for(let i=0;i<72;i++){
 let x=i,path=new Set()
 while(x!==goal){
  assert(!path.has(x));path.add(x)
  let n=mazeHelp(x),d=n-x
  assert(neighbors(n).includes(x))
  assert.equal(nextCell(x,Math.abs(d)===11?-Math.sign(d):d),n)
  x=n
 }
}
console.log('Rules verified. All maze positions can reach the exit. Unique gear fit. Multiple valid balances.')
