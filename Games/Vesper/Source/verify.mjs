import * as R from './logic.mjs'
import {advice} from './solve.mjs'
import fs from 'node:fs'
let s=R.begin(),counts={},states={},actions=[]
for(let j=0;j<400&&!s.final;j++){
 let k=R.stage(s),a=advice(s)
 counts[k]=(counts[k]||0)+1
 if(!states[k])states[k]=s
 let b=a&&R.step(s,a)
 if(!b)throw Error([j,k,JSON.stringify(a)])
 actions.push(a);s=b
}
console.log(actions.length,counts)
if(!s.final)throw Error('unfinished')
states.end=s
fs.writeFileSync('sequence.json',JSON.stringify({states,actions}))
