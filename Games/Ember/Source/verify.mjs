import assert from 'node:assert/strict'
import * as R from './logic.mjs'
import * as S from './solve.mjs'
import route from './path.json' with {type:'json'}
const A=R.art
const start=k=>structuredClone(route[route.findIndex(v=>v.a.k===k)-1].s)
const step=(s,k,i=0,n=1)=>{const v=R.act(s,{k,i,n});assert(v,k);return v}
function pursue(s,stop){
 for(let i=0;i<300&&!stop(s);i++){const a=S.plan(s);assert(a,R.stage(s));s=step(s,a.k,a.i,a.n)}
 assert(stop(s));return s
}
// The worn song has exactly one completion that ends at the lamppost.
function fits(pattern,end){
 let out=[]
 ;(function rec(i,t){
  if(t.length===pattern.length){if(!end||i===R.POST)out.push(t);return}
  for(let d=0;d<4;d++){
   if(A.worn.includes(t.length)?false:d!==A.song[t.length])continue
   let j=R.walk(i,d);if(j>=0)rec(j,[...t,d])
  }
 })(R.HOME,[])
 return out
}
assert.equal(fits(A.song,true).length,1)
assert(fits(A.song,false).length>1,'the lamppost should be needed to restore the song')
assert(A.song.length<=R.TAPE)
assert.deepEqual(R.route(A.song).indexOf(R.POST),A.song.length)
// The first round is shorter than the song, so the ribbon cannot match by accident on a direct walk.
assert(S.pathTo(R.HOME,R.POST,99).length<A.song.length)
// Shadows: no arrangement within the budget other than minimal ones, and the canonical one fits.
let t={...R.begin(),stacks:S.stacks};assert(R.shadowed(t));assert.equal(R.used(t),A.blocks)
let lower=0
;(function rec(k,h,left){
 if(k===16){if(R.same(R.wall(h,0),A.cols)&&R.same(R.wall(h,1),A.rows))lower=Math.max(lower,left);return}
 let r=k>>2,c=k&3
 for(let v=0;v<=Math.min(A.rows[r],A.cols[c],left);v++){h[k]=v;rec(k+1,h,left-v)}
 h[k]=0
})(0,Array(16).fill(0),A.blocks)
assert.equal(lower,0,'the shadows need the whole budget')
// The ledger has one fixed point.
let fixed=0
for(let n=0;n<7**7;n++){let d=[],m=n;for(let i=0;i<7;i++){d.push(m%7);m=Math.floor(m/7)}if(d.every((_,i)=>R.agree(d,i)))fixed++}
assert.equal(fixed,1)
assert(R.counted({drums:S.tally}))
// Detours: a full ribbon stops the walker; rewinding sends him home; the lantern may visit any hook.
s0:{
 let s=R.begin()
 for(let i=0;i<7;i++)s=step(s,'go',i%2?2:0)
 for(let i=0;i<7;i++)s=step(s,'go',i%2?2:0)
 assert.equal(s.tape.length,R.TAPE);assert.equal(R.act(s,{k:'go',i:0}),undefined)
 s=step(s,'rewind');assert.equal(s.man,R.HOME)
}
t=start('hang');t=step(step(step(t,'hang',2),'hang',0),'hang',1)
assert(pursue(t,v=>v.final).final)
// After lighting, the walker waits until the comb is uncovered.
t=start('hang');assert.equal(R.act(t,{k:'go',i:3}),undefined);assert.equal(R.act(t,{k:'rewind'}),undefined)
// A wrong song can be played without penalty, and the lantern may already be home when the song is right.
t=start('rewind');assert.deepEqual(step(t,'play'),t)
t=step(t,'hang',0);t=pursue(t,v=>R.sung(v));t=step(t,'play');assert(t.final)
// Blocks: reversing an empty stack draws what is left of the budget.
t=start('stack');t=step(t,'stack',0,-1);assert.equal(t.stacks[0],4)
console.log('Ember logic verified')
