import * as R from './logic.mjs'
import * as S from './solve.mjs'
import assert from 'node:assert/strict'
import fs from 'node:fs'
let s=R.begin(),seq=[],ct={}
for(let i=0;i<400&&!s.final;i++){
 let a=S.plan(s)
 if(!a)throw Error(R.stage(s))
 let t=R.act(s,a)
 assert(t,a.k+' '+R.stage(s))
 ct[a.k]=(ct[a.k]||0)+1
 seq.push({a,s:t})
 s=t
}
assert(s.final)
console.log(ct,seq.length)
fs.writeFileSync('path.json',JSON.stringify(seq))
