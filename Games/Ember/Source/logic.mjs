// EMBER • the rules of the lamplighter's cabinet, independent of rendering.
import art from './round.json' with {type:'json'}
export {art}
export const W=5,H=4,HOME=15,POST=4,TAPE=14,mod=(a,n)=>(a%n+n)%n
export const same=(a,b)=>a.length===b.length&&a.every((x,i)=>b[i]===x)
export function step(i,d){
 let x=i%W+[0,1,0,-1][d],y=Math.floor(i/W)+[-1,0,1,0][d]
 return x<0||x>=W||y<0||y>=H?-1:x+y*W
}
export const open=(i,j)=>art.edges.some(([a,b])=>a===i&&b===j||a===j&&b===i)
export function walk(i,d){let j=step(i,d);return j>=0&&open(i,j)?j:-1}
// The ribbon's punched route, cell by cell
export function route(tape){let i=HOME,a=[i];for(let d of tape){i=walk(i,d);a.push(i)}return a}
export const used=s=>s.stacks.reduce((a,b)=>a+b,0)
// Lantern at the mouth throws the columns onto the back wall; at the side, the rows onto the north wall.
export const wall=(h,k)=>Array.from({length:4},(_,j)=>Math.max(...Array.from({length:4},(_,i)=>h[k?j*4+i:i*4+j])))
export const shadowed=s=>same(wall(s.stacks,0),art.cols)&&same(wall(s.stacks,1),art.rows)
export const count=(d,i)=>d.filter(v=>v===i).length
export const agree=(d,i)=>d[i]===count(d,i)
export const counted=s=>s.drums.every((_,i)=>agree(s.drums,i))
export const sung=s=>same(s.tape,art.song)
export function begin(){
 return {v:1,man:HOME,tape:[],lit:0,lamp:0,stacks:Array(16).fill(0),doors:0,drums:Array(7).fill(0),lid:0,dials:[0,0,0],shutter:0,played:0,final:0}
}
export function stage(s){
 if(s.final)return 'end'
 if(!s.lit)return 'round'
 if(!shadowed(s))return s.lamp?'shadow':'carry'
 if(!s.doors)return 'east'
 if(!counted(s))return 'tally'
 if(!s.lid)return 'lid'
 if(!s.shutter)return 'field'
 if(!s.played){
  if(sung(s))return 'play'
  if(!s.tape.length)return 'song'
  return 'listen'
 }
 return 'home'
}
export const focus=s=>({round:'front',carry:'theatre',shadow:'theatre',east:'east',tally:'east',lid:'top',field:'field',listen:'front',song:'front',play:'front',home:'top',end:'free'})[stage(s)]
export const walking=s=>!s.final&&(!s.lit||s.shutter&&!s.played)
export function act(old,{k,i=0,n=1}){
 let s=structuredClone(old)
 if(s.final)return
 switch(k){
 case 'go':{
  if(!walking(s)||s.tape.length>=TAPE)return
  let j=walk(s.man,i)
  if(j<0)return
  s.man=j;s.tape.push(i)
  if(j===POST)s.lit=1
  break
 }
 case 'rewind':
  if(!walking(s)||!s.tape.length)return
  s.man=HOME;s.tape=[];break
 case 'hang':
  if(!s.lit||s.lamp===i)return
  s.lamp=i
  if(i===0&&s.played)s.final=1
  break
 case 'stack':{
  if(!s.lit||shadowed(s)||i<0||i>15)return
  let h=s.stacks[i],spare=art.blocks-used(s)
  if(n>0)s.stacks[i]=h<4&&spare>0?h+1:0
  else if(h)s.stacks[i]=h-1
  else if(spare)s.stacks[i]=Math.min(4,spare)
  else return
  break
 }
 case 'unlatch':if(!shadowed(s)||s.doors)return;s.doors=1;break
 case 'drum':if(!s.doors||counted(s))return;s.drums[i]=mod(s.drums[i]+n,7);break
 case 'lid':if(!counted(s)||s.lid)return;s.lid=1;break
 case 'dial':
  if(!s.lid||s.shutter)return
  s.dials[i]=mod(s.dials[i]+n,10)
  if(same(s.dials,art.code))s.shutter=1
  break
 case 'play':
  if(!s.shutter||s.played)return
  if(sung(s)){s.played=1;if(s.lamp===0)s.final=1}
  break
 default:return
 }
 return s
}
