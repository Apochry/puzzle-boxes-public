import art from './pattern.json' with {type:'json'}
import lace from './lace.json' with {type:'json'}
import seeds from './seeds.json' with {type:'json'}
export {art,lace,seeds}
export const position=i=>seeds.findIndex(pair=>pair.includes(i))
export const printed=i=>{let j=position(i);return j===-1?-1:(j+(seeds[j][0]===i?0:3))%7}
export const collected=s=>!s.book.includes(-1)
export const planted=s=>collected(s)&&s.book.every((k,i)=>printed(k)===i)
export function loop(path){
 if(path.length<5||path.at(-1)!==0)return false
 let edges=stitched(path)
 return lace.cells.every((c,j)=>lace.clues[j]<0||c.filter(e=>edges.has(e)).length===lace.clues[j])
}
export function stitched(path){
 const a=new Set()
 for(let j=1;j<path.length;j++)a.add(lace.edges.findIndex(e=>e.includes(path[j])&&e.includes(path[j-1])))
 return a
}
export const mod=(a,n)=>(a%n+n)%n
export const weave=[0,1,1,0,1,0,0,1,0,1],notes=[[0,2,4,1,3],[3,1,2,0,4]]
export const tune=weave.map((c,i)=>notes[c][weave.slice(0,i).filter(q=>q===c).length])
export const hours=[4,9,7],finalTree=[0,1,2,3,4,5,6]
export const same=(t,u)=>t.every((x,i)=>u[i]===x)
export function begin(){
 return {v:1,time:[9,5,3],latch:[0,0],desk:0,port:0,men:[...art.ports[0]],wings:[0,0],grove:Array(16).fill(1),ice:[...art.ice],hand:[],plates:[],tilt:[0,0],phrase:0,bolt:[0,0],song:0,roof:0,rails:[...art.rails],run:0,thread:[0],lace:0,book:Array(7).fill(-1),trays:[0,0],buds:[3,5,4,2,1,6,0],harvest:0,final:0}
}
export const grown=s=>same(s.grove,art.trees)
export const landed=s=>same(s.ice,art.goals)
export const spring=s=>planted(s)&&same(s.buds,finalTree)
export const noon=s=>same(s.time,[0,0,0])
export function stage(s){
 if(s.final)return 'end'
 if(s.harvest)return same(s.time,hours)?'strike':'return'
 if(s.trays.every(Boolean)&&!s.lace)return loop(s.thread)?'sewn':'lace'
 if(s.lace)return !collected(s)||same(s.buds,finalTree)&&!planted(s)?'herb':spring(s)?'read':'garden'
 if(s.run)return 'split'
 if(s.roof)return 'rail'
 if(s.song===10)return 'open'
 if(s.bolt.every(Boolean))return 'song'
 if(s.phrase===5)return 'locks'
 if(s.plates.length===2)return aligned(s)?'play':'mask'
 if(s.port===2){
  if(s.wings[0]&&!s.plates.includes(0)&&!s.hand.includes(0))return grown(s)?'brass':'forest'
  if(s.wings[1]&&!s.plates.includes(1)&&!s.hand.includes(1))return landed(s)?'silver':'lake'
  if(s.plates.length+s.hand.length===2)return 'dock'
  return s.wings[0]?'right':'left'
 }
 if(s.desk)return s.port?'suns':'snow'
 if(!noon(s))return 'clock'
 return s.latch.every(Boolean)?'fold':'latch'
}
export const focus=s=>({
 clock:'front',latch:'front',fold:'front',snow:'desk',suns:'desk',left:'west',right:'east',forest:'west',lake:'east',brass:'westDesk',silver:'eastDesk',dock:'rear',mask:'rear',play:'rear',locks:'rear',song:'hart',open:'hart',rail:'rail',split:'rail',lace:'lace',sewn:'lace',herb:'herb',garden:'garden',read:'garden',return:'front',strike:'front',end:'free'
})[stage(s)]
export function sight(g,i){
 const a=[]
 for(let n=0;n<4;n++)a.push(g[i<8?(i%4)*4+n:n*4+i%4])
 if(i%8>=4)a.reverse()
 return a.filter((x,j)=>a.slice(0,j).every(t=>t<x)).length
}
export function unique(g,i){
 const ids=Array.from({length:4},(_,j)=>g[i<4?4*i+j:4*j+i-4])
 return new Set(ids).size===4
}
export function clock(t,i,n,second){
 let m=second?[[1,0,-1],[1,1,0],[0,1,2]]:[[1,1,0],[0,1,1],[0,0,1]]
 return t.map((k,j)=>mod(k+m[i][j]*n,12))
}
export function step(i,d,w,h){
 let x=i%w+[0,1,0,-1][d],y=Math.floor(i/w)+[-1,0,1,0][d]
 return x<0||x>=w||y<0||y>=h?-1:x+y*w
}
export function maze(t,d){
 return t.map((i,k)=>{
 const j=step(i,k?mod(-d,4):d,7,4)
 return art.mazes[k].some(e=>e.includes(i)&&e.includes(j))?j:i
 })
}
export function drift(t,d){
 const a=[...t]
 for(let i of [0,1,2].sort((i,j)=>(d===0||d===3?1:-1)*(t[i]-t[j]))){
  for(;;){
   const j=step(a[i],d,6,5)
   if(j<0||art.rock.includes(j)||a.includes(j))break
   a[i]=j
  }
 }
 return a
}
export function apertures(s){
 return art.pips.map((_,i)=>i).filter(i=>s.plates.every(k=>{
  let j=i
  for(let n=0;n<s.tilt[k];n++)j=(4-j%5)*5+Math.floor(j/5)
  return art.masks[k].includes(j)
 }))
}
export function aligned(s){
 const a=apertures(s)
 return a.length===5&&art.code.every(i=>a.includes(i))
}
export function travel(tiles){
 let i=0,d=1,g=[...tiles],trip=[],stops=[],bad=false,past=new Set()
 while(i>=0&&trip.length<48){
  let key=i+'-'+d+'-'+g.join('')
  if(past.has(key))break
  past.add(key)
  const v=g[i],out=v?(d^(v===1?1:3)):d
  if(art.stops.includes(i)&&!stops.includes(i)){
   if(i!==art.stops[stops.length])bad=true
   stops.push(i)
  }
  trip.push({i,d,out,v,rails:g,stops:[...stops],bad})
  if(art.flip.includes(i)){g=[...g];g[i]=3-v}
  const j=step(i,out,6,4)
  if(j<0&&i===23&&out===1&&stops.length===4&&!bad)return {trip,ok:true}
  d=out;i=j
 }
 return {trip,ok:false}
}
export function graft(t,i,n=1){
 const a=[...t],cell=[6,i*2,i*2+1]
 cell.forEach((k,j)=>a[cell[mod(j+n,3)]]=t[k])
 return a
}
export function act(old,{k,i=0,n=1}){
 let s=structuredClone(old)
 if(s.final)return
 switch(k){
 case 'dial':
  if(s.desk||noon(s)&&!s.harvest)return
  s.time=clock(s.time,i,n,!!s.harvest);break
 case 'clasp':if(!noon(s)||s.desk||s.harvest||s.latch[i])return;s.latch[i]=1;break
 case 'boss':
  if(s.harvest&&same(s.time,hours))s.final=1
  else if(!s.harvest&&s.latch.every(Boolean)&&!s.desk)s.desk=1
  else return
  break
 case 'go':
  if(!s.desk||s.port===2)return
  s.men=maze(s.men,i)
  if(same(s.men,old.men))return
  if(same(s.men,art.ports[s.port+1]))s.port++
  break
 case 'home':
  if(s.port===2||!s.desk)return
  s.men=[...art.ports[s.port]];break
 case 'wing':
  if(s.wings[i]||s.port!==2)return
  s.wings[i]=1;break
 case 'tree':
  if(!s.wings[0]||grown(s))return
  s.grove[i]=mod(s.grove[i]-1+n,4)+1;break
 case 'wind':
  if(!s.wings[1]||landed(s))return
  s.ice=drift(s.ice,i)
  if(same(s.ice,old.ice))return
  break
 case 'resetIce':if(!s.wings[1]||landed(s))return;s.ice=[...art.ice];break
 case 'plate':if(s.hand.includes(i)||s.plates.includes(i)||!s.wings[i]||!(i?landed(s):grown(s)))return;s.hand.push(i);break
 case 'dock':if(!s.hand.includes(i))return;s.plates.push(i);s.hand=s.hand.filter(j=>j!==i);break
 case 'lever':
  if(s.plates.length<2||s.phrase===5)return
  s.tilt[i]=mod(s.tilt[i]+n,4);s.phrase=0;break
 case 'pin':
  if(s.plates.length!==2||!apertures(s).includes(i)||s.phrase===5)return
  if(aligned(s)&&art.pips[i]===s.phrase+1)s.phrase++
  else s.phrase=0
  break
 case 'bolt':if(s.phrase!==5||s.bolt[i])return;s.bolt[i]=1;break
 case 'ring':
  if(!s.bolt.every(Boolean)||s.song===10)return
  s.song=tune[s.song]===i?s.song+1:0;break
 case 'lift':if(s.song!==10||s.roof)return;s.roof=1;break
 case 'point':
  if(!s.roof||s.run||!art.points.includes(i))return
  s.rails[i]=3-s.rails[i];break
 case 'train':if(!s.roof||s.run)return;s.run=+travel(s.rails).ok;break
 case 'redo':if(!s.roof||s.run)return;s.rails=[...art.rails];break
 case 'pull':if(!s.run||s.trays[i])return;s.trays[i]=1;break
 case 'sew':{
  if(!s.trays.every(Boolean)||s.lace||loop(s.thread))return
  let p=s.thread,q=p.at(-1)
  if(![0,1,2,3].some(d=>step(q,d,8,5)===i))return
  if(i===p.at(-2))p.pop()
  else if(!p.includes(i)||i===0&&p.length>3&&loop([...p,0]))p.push(i)
  else return
  break
 }
 case 'unwind':if(s.lace||loop(s.thread))return;s.thread=[0];break
 case 'slide':if(!loop(s.thread)||s.lace)return;s.lace=1;break
 case 'press':{
  let j=position(i)
  if(j<0||!s.lace||spring(s)||s.book[j]===i)return
  s.book[j]=i;break
 }
 case 'drive':if(!s.lace||spring(s))return;s.buds=graft(s.buds,i,n);break
 case 'raise':if(!spring(s)||s.harvest)return;s.harvest=1;s.desk=0;break
 default:return
 }
 return s
}
