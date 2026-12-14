import * as R from './logic.mjs'
const A=R.art
// One minimal arrangement: each tall stack serves a row and a column at once.
export const stacks=(()=>{let h=Array(16).fill(0);h[2*4+0]=4;h[0*4+3]=3;h[3*4+1]=2;h[3*4+2]=2;h[1*4+1]=1;return h})()
export const tally=[3,2,1,1,0,0,0]
export function pathTo(from,goal,limit){
 let q=[[from,[]]],seen=new Set([from])
 for(let [i,p] of q){
  if(i===goal)return p
  if(p.length>=limit)continue
  for(let d=0;d<4;d++){let j=R.walk(i,d);if(j>=0&&!seen.has(j)){seen.add(j);q.push([j,[...p,d]])}}
 }
 return null
}
const near=(a,b,n)=>R.mod(b-a,n)<=n/2?1:-1
export function plan(s){
 const st=R.stage(s),move=(k,i=0,n=1)=>({k,i,n})
 switch(st){
 case 'round':{
  let p=pathTo(s.man,R.POST,R.TAPE-s.tape.length)
  return p?move('go',p[0]):move('rewind')
 }
 case 'carry':return move('hang',1)
 case 'shadow':{
  let i=s.stacks.findIndex((h,j)=>h>stacks[j])
  if(i>=0)return move('stack',i,-1)
  return move('stack',s.stacks.findIndex((h,j)=>h<stacks[j]))
 }
 case 'east':return move('unlatch')
 case 'tally':{let i=s.drums.findIndex((v,j)=>v!==tally[j]);return move('drum',i,near(s.drums[i],tally[i],7))}
 case 'lid':return move('lid')
 case 'field':{let i=s.dials.findIndex((v,j)=>v!==A.code[j]);return move('dial',i,near(s.dials[i],A.code[i],10))}
 case 'song':case 'listen':{
  let t=s.tape
  if(t.every((d,j)=>d===A.song[j]))return move('go',A.song[t.length])
  return move('rewind')
 }
 case 'play':return move('play')
 case 'home':return move('hang',0)
 }
}
