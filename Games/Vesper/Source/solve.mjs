import * as R from './logic.mjs'
import city from './city.mjs'
const act=(name,i=0,n=1)=>({name,i,n})
const compass=R.range(4).map(i=>act('move',i))
function both(name,count){return R.range(count).flatMap(i=>[act(name,i),act(name,i,-1)])}
const cache=new Map()
export function first(tag,state,test,actions,apply){
 const key=k=>tag+k.join('.')
 if(cache.has(key(state)))return cache.get(key(state))
 let nodes=[state],seen=new Set([state.join('.')]),previous=[null]
 for(let a=0;a<nodes.length;a++){
  const u=nodes[a]
  if(test(u)){
   let hit
   while(a>0){
    let [last,t]=previous[a];hit=t;a=last
    if(tag!=='walk'&&tag!=='roll')cache.set(key(nodes[a]),hit)
   }
   return hit
  }
  for(const t of typeof actions==='function'?actions(u):actions){
   const v=apply(u,t)
   if(!v)continue
   let h=v.join('.')
   if(!seen.has(h)){
    seen.add(h);nodes.push(v);previous.push([a,t])
   }
  }
 }
}
function weave(path){
 if(path.length===28)return path
 let u=path.at(-1)
 for(let j of [u-7,u+1,u+7,u-1])if(R.extend(path,j)){
  let v=weave([...path,j])
  if(v)return v
 }
}
const path=weave([0])
export function advice(s,stage=R.stage(s)){
 switch(stage){
 case 'front':return first('walk',s.hart,h=>R.home({hart:h}),compass,(p,t)=>R.walk(p,t.i))
 case 'pull':return act('drawer')
 case 'drawer':return act('key',s.docked.indexOf(0))
 case 'eastTop':case 'westTop':{
  let j=+(stage==='eastTop'),u=s.ward[j],goal=R.keycode[j],i=u.findIndex((v,k)=>goal[k]!==v)
  if(i===-1)return
  return act('ward',i+3*j,R.mod(goal[i]-u[i],8)<=4?1:-1)
 }
 case 'balance':{
  let goal=[2,1,3,0,4]
  if(s.carried>=0)return act('hook',goal[s.carried])
  return act('mass',s.mass.findIndex((v,j)=>v!==goal[j]))
 }
 case 'spectrum':{
  let goal=R.patterns[s.glass],j=s.mask.findIndex((v,i)=>v!==goal[i])
  return (s.mask[j]>=4)!==(goal[j]>=4)?act('flip',j):act('mask',j,R.mod(goal[j]-s.mask[j],4)===3?-1:1)
 }
 case 'pawl':return act('pawl',s.pawl.indexOf(0))
 case 'loom':{
  let k=s.thread.findIndex((v,j)=>path[j]!==v)
  return act('pin',k>=0?path[k-1]:path[s.thread.length])
 }
 case 'folio':return act('folio')
 case 'city':{
  let i=[4,0,1,2,3].find(i=>city.goal[i]!==s.city[i])
  return act('cast',i,Math.sign(city.goal[i]-s.city[i]))
 }
 case 'extend':return act('handle',s.pull.indexOf(0))
 case 'dice':return first('roll',s.die,die=>R.landed({die}),p=>[-5,-1,1,5].map(d=>act('roll',p[0]+d)),(p,t)=>R.roll(p,t.i))
 case 'mirrors':return first('mirror',s.mirror,mirror=>R.lit({mirror}),R.range(12).map(i=>act('reflector',i)),(p,t)=>R.reflect(p,t.i))
 case 'score':return R.aligned(s.drum)?act('play'):first('canon',s.drum,R.aligned,both('drum',3).slice(2),(p,t)=>p.map((v,i)=>i===t.i?R.mod(v+t.n,12):v))
 case 'bells':return act('note',R.melody[s.music.length])
 case 'pendant':return act('pendant')
 case 'finial':return act('fin',s.fin.indexOf(0))
 case 'lock':return first('lock',s.cams,R.clear,both('slide',7),(p,t)=>R.slide(p,t.i,t.n))
 case 'doors':return act('split')
 case 'orbits':return first('sky',[...R.pattern(s.planets)],p=>p.join('')===R.sky,both('orbit',2),(p,t)=>R.turn(p,t.i,t.n))
 case 'rise':return act('sun')
 case 'light':{
  let dst=!s.wing[0]?[0,-3]:!s.wing[1]?[3,0]:[0,0],i=dst[0]===s.angle[0]?1:0
  return act('beam',i,Math.sign(dst[i]-s.angle[i]))
 }
 case 'dawn':return act('dawn')
 }
}
