import * as R from './logic.mjs'
import * as S from './solve.mjs'
import assert from 'node:assert/strict'
let s=R.begin(),seq=[],ct={}
for(let i=0;i<500&&!s.final;i++){
 let a=S.plan(s)
 if(!a)throw Error(R.stage(s))
 let t=R.act(s,a)
 assert(t,a.k)
 ct[a.k]=(ct[a.k]||0)+1
 seq.push({a,s:t})
 s=t
}
console.log(ct,seq.length,S.trains().map(q=>R.travel(q).trip.length))
assert(s.final)
for(let k=0;k<4;k++)for(let j=0;j<4;j++){const test={...s,tilt:[k,j]};assert.equal(R.aligned(test),k===3&&j===2)}
import fs from 'node:fs'
fs.writeFileSync('path.json',JSON.stringify(seq))

