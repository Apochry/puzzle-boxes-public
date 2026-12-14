import * as R from './logic.mjs'
const A=R.art
const moves=(...keys)=>keys.map(i=>[i,1])
function bfs(src,dst,next,choices,cut=5000){
 let q=[[src,[]]],seen=new Set([src.join()])
 for(let a=0;a<q.length&&a<cut;a++){
  let [s,path]=q[a]
  if(R.same(s,dst))return path
  for(let m of choices){
   let t=next(s,...m),k=t.join()
   if(!seen.has(k)){seen.add(k);q.push([t,[...path,m]])}
  }
 }
 return null
}
export const pathMaze=(s)=>bfs(s.men,A.ports[s.port+1],R.maze,moves(0,1,2,3))
export const pathIce=s=>bfs(s.ice,A.goals,R.drift,moves(0,1,2,3))
export const pathGarden=s=>bfs(s.buds,R.finalTree,R.graft,moves(0,1,2))
export const pathClock=s=>bfs(s.time,s.harvest?R.hours:[0,0,0],(t,i,n)=>R.clock(t,i,n,!!s.harvest),moves(0,1,2))
let wins
export function trains(){
 if(!wins){
  wins=[]
  for(let n=0;n<1<<A.points.length;n++){
   let r=[...A.rails]
   A.points.forEach((i,j)=>{if((n>>j)&1)r[i]=3-r[i]})
   if(R.travel(r).ok)wins.push(r)
  }
 }
 return wins
}
const ASeed=s=>R.seeds.find(([k],i)=>k!==s.book[i])[0]
export function plan(s){
 const st=R.stage(s)
 let move=(k,i=0,n=1)=>({k,i,n})
 switch(st){
 case 'clock':case 'return':return move('dial',...pathClock(s)[0])
 case 'latch':return move('clasp',s.latch.indexOf(0))
 case 'strike':case 'fold':return move('boss')
 case 'snow':case 'suns':return move('go',...pathMaze(s)[0])
 case 'left':case 'right':return move('wing',+(st==='right'))
 case 'forest':return move('tree',A.trees.findIndex((x,i)=>s.grove[i]!==x))
 case 'lake':return pathIce(s)?move('wind',...pathIce(s)[0]):move('resetIce')
 case 'brass':case 'silver':return move('plate',+(st==='silver'))
 case 'dock':return move('dock',s.hand[0])
 case 'mask':return move('lever',+(s.tilt[0]===3))
 case 'play':return move('pin',A.code[s.phrase])
 case 'locks':return move('bolt',s.bolt.indexOf(0))
 case 'song':return move('ring',R.tune[s.song])
 case 'open':return move('lift')
 case 'rail':{
  let p=trains().map(t=>A.points.filter(i=>t[i]!==s.rails[i])).sort((a,b)=>a.length-b.length)[0]
  return p.length?move('point',p[0]):move('train')
 }
 case 'split':return move('pull',s.trays.indexOf(0))
 case 'lace':{
  let p=s.thread,a=R.lace.path
  if(p[1]===a.at(-1))a=[0,...a.slice(1).reverse()]
  return move('sew',p.every((v,j)=>v===a[j])?(a[p.length]??0):p.at(-2))
 }
 case 'sewn':return move('slide')
 case 'herb':return move('press',ASeed(s))
 case 'garden':if(!R.planted(s))return move('press',ASeed(s))
 return move('drive',...pathGarden(s)[0])
 case 'read':return move('raise')
 }
}
