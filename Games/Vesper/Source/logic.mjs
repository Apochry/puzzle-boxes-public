// VESPER • deterministic state transitions independent of rendering
import market from './city.mjs'
export const shaded=s=>s.city.every((v,j)=>v===market.goal[j])
export const mod=(v,n)=>((v%n)+n)%n, range=n=>Array.from({length:n},(_,j)=>j), side=i=>2*i-1
export const trails=[[[3, 4], [12, 17], [5, 6], [4, 9], [0, 5], [16, 17], [1, 6], [11, 16], [17, 18], [9, 14], [10, 11], [8, 9], [18, 19], [12, 13], [6, 7], [5, 10], [14, 19], [10, 15], [2, 7], [3, 8], [8, 13]], [[17, 18], [12, 13], [0, 1], [14, 19], [3, 8], [12, 17], [8, 9], [6, 7], [7, 12], [1, 2], [16, 17], [2, 3], [2, 7], [18, 19], [11, 16], [15, 16], [5, 10], [3, 4], [10, 11], [7, 8], [1, 6]]]
export const wards=[[[[0, 1], [0, 1, 2], [1]], [[1], [0, 1], [0, 1], [0]], 2], [[[0, 1], [0], [0, 1, 2]], [[0, 1], [0], [0], [1]], 2], [[[2], [1], [1, 2]], [[0, 1], [0, 1], [0, 1], [0, 1]], 2], [[[1, 2], [0, 2], [0]], [[0, 1], [0, 1], [0], [1]], 0], [[[0, 2], [2], [2]], [[1], [0, 1], [0], [1]], 0]]
export const keycode=[[6,1,4],[3,7,2]],arms=[-4,-2,-1,2,3]
export const sheets=['110001100','100011001','110101001'], patterns=[[5,2,7],[3,4,1]]
export const marked=[3,18,12,17,22,25], lines=[4,15,16,14]
export const rolls={28:4,14:3,21:6,6:3,23:4,11:5,13:3},holes=[2,7,1,18,27],stars=[9,29,0]
export const mirrors=[4,15,16,19,0,2,33,3,32,24,22,21], links=[1,0,-1,2,-1,3,3,-1,1,0,-1,2], lenses=[[27,9,11],[23,12]]
export const drums=[[6,5,1,10],[11,2,10,7],[0,1,3,6]],melody=[1,4,0,3,1,2]
export const wheels=[range(8),[8,9,10,11,12,3,13,1]],start='10011001022101',sky='02020000111111'
export const begin=()=>({
 v:3,hart:[15,19],drawer:0,docked:[0,0],ward:[[0,0,0],[0,0,0]],opened:[0,0],
 mass:[-1,-1,-1,-1,-1],carried:-1,mask:[0,0,0],glass:0,
 pawl:[0,0],thread:[0],folio:0,city:[0,0,0,0,0],pull:[0,0],
 die:[25,1,2,3,0],mirror:[0,1,0,1,0,1,1,1,0,0,0,0],
 drum:[0,0,0],canon:0,music:[],lid:0,fin:[0,0],cams:[1,1,0,0,0,0,0],doors:0,
 planets:range(14),rise:0,angle:[-2,-1],wing:[0,0],final:0
})
export const home=s=>s.hart[0]===4&&s.hart[1]===0
export function walk(p,dir){
 return p.map((x,i)=>{
  let y=x+[-5,1,5,-1][dir]
  return trails[i].some(([a,b])=>a===x&&b===y||b===x&&a===y)?y:x
 })
}
export function torque(weights){
 return weights.reduce((v,p,j)=>v+(p<0?0:arms[p]*(j+1)),0)
}
export const balanced=s=>!s.mass.includes(-1)&&!torque(s.mass)
export function panes(dials){
 return dials.map((v,j)=>{
  let p=sheets[j].split('')
  if(v>=4)p=[2,1,0,5,4,3,8,7,6].map(k=>p[k])
  for(let i=0;i<v%4;i++)p=[6,3,0,7,4,1,8,5,2].map(k=>p[k])
  return p
 }).reduce((v,p,i)=>v.map((k,j)=>k+Number(p[j])*2**i),Array(9).fill(0))
}
export function extend(path,k){
 if(k===undefined||k<0||k>=28||path.includes(k))return false
 let i=path.at(-1),j=path.at(-2)
 if(![1,7].includes(Math.abs(i-k))||Math.abs(k%7-i%7)>1)return false
 if(k===27&&path.length!==27)return false
 if(marked.includes(i)&&2*i===j+k||lines.includes(i)&&2*i!==j+k)return false
 return true
}
export const woven=s=>s.thread.length===28&&s.thread.at(-1)===27,spread=s=>s.pull.every(Boolean)
export function roll(die,k){
 let [i,u,r,b,h]=die,d=k-i
 if(k<0||k>=30||holes.includes(k)||![1,5].includes(Math.abs(d))||Math.abs(i%5-k%5)>1)return
 let [a,v,w]=d===1?[7-r,u,b]:d===-1?[r,7-u,b]:d===-5?[7-b,r,u]:[b,r,7-u]
 if(rolls[k]&&rolls[k]!==a)return
 return [k,a,v,w,stars.includes(k)?h|(1<<stars.indexOf(k)):h]
}
export const landed=s=>s.die[0]===4&&s.die[4]===7
export function trace(mirror,i){
 let x=i*4,y=7,dx=0,dy=-1,path=[]
 for(let k=0;k<80;k++){
  x+=dx;y+=dy
  if(y<0||x<0||x>4||y>6)break
  const p=y*5+x
  path.push(p)
  let n=mirrors.indexOf(p)
  if(n>=0)[dx,dy]=mirror[n]?[dy,dx]:[-dy,-dx]
 }
 let ok=x===1+i*2&&y===-1
 return {path,exit:[x,y],ok,solved:ok&&lenses[i].every(v=>path.includes(v))}
}
export const lit=s=>[0,1].every(i=>trace(s.mirror,i).solved)
export function reflect(m,k){
 return m.map((v,i)=>i===k||links[i]>=0&&links[i]===links[k]?1-v:v)
}
export function aligned(r){return new Set(drums.flatMap((p,i)=>p.map(v=>mod(v+r[i],12)))).size===12}
export function slide(c,j,d){
 const x=c[j],t=x+d,n=c.slice()
 if(j<2){
  if(t<0||t>2)return
  for(let k=j;k<5;k+=2)if(!wards[k][1][c[k+2]].includes(Math.min(t,x)))return
 }else{
  if(t<0||t>3)return
  const [rows,,gate]=wards[j-2],u=j%2
  if(!rows[Math.min(t,x)].includes(c[u])||!Math.min(t,x)&&gate!==c[1-u])return
 }
 n[j]=t
 return n
}
export const clear=c=>c.slice(2).every(n=>n===3)
export function turn(p,i,d){
 let t=p.slice(),u=wheels[i]
 for(let j=0;j<8;j++)t[u[mod(j+d,8)]]=p[u[j]]
 return t
}
export const pattern=p=>p.map(i=>start[i]).join('')
export const sorted=s=>pattern(s.planets)===sky
export const ready=s=>s.wing.every(Boolean)&&s.angle.every(a=>a===0)
export function stage(s){
 if(!home(s))return 'front'
 if(!s.drawer)return 'pull'
 if(!s.docked.every(Boolean))return 'drawer'
 if(!s.opened[0])return 'westTop'
 if(!s.opened[1])return 'eastTop'
 if(!balanced(s))return 'balance'
 if(s.glass<2)return 'spectrum'
 if(!s.pawl.every(Boolean))return 'pawl'
 if(!woven(s))return 'loom'
 if(!s.folio)return 'folio'
 if(!shaded(s))return 'city'
 if(!spread(s))return 'extend'
 if(!landed(s))return 'dice'
 if(!lit(s))return 'mirrors'
 if(!s.canon)return 'score'
 if(s.music.length<6)return 'bells'
 if(!s.lid)return 'pendant'
 if(!s.fin.every(Boolean))return 'finial'
 if(!clear(s.cams))return 'lock'
 if(!s.doors)return 'doors'
 if(!sorted(s))return 'orbits'
 if(!s.rise)return 'rise'
 if(!ready(s))return 'light'
 return s.final?'end':'dawn'
}
export function step(s,{name,i=0,n=1}){
 let b=structuredClone(s)
 if(s.final)return
 switch(name){
 case 'move':
  if(home(s))return
  b.hart=walk(s.hart,i);break
 case 'zero':
  if(home(s))return
  b.hart=[15,19];break
 case 'drawer':
  if(!home(s)||s.drawer)return
  b.drawer=1;break
 case 'key':
  if(!s.drawer||s.docked[i])return
  b.docked[i]=1;break
 case 'ward':{
  let j=Math.floor(i/3),k=i%3
  if(!s.docked[j]||s.opened[j])return
  b.ward[j][k]=mod(s.ward[j][k]+n,8)
  if(b.ward[j].join()==keycode[j].join())b.opened[j]=1
  break}
 case 'mass':
  if(!s.opened[0]||balanced(s))return
  if(s.carried===i){b.mass[i]=-1;b.carried=-1}
  else if(s.carried>=0&&s.mass[i]!==-1){b.mass[s.carried]=s.mass[i];b.mass[i]=s.mass[s.carried];b.carried=-1}
  else b.carried=i
  break
 case 'hook':{
  if(!s.opened[0]||s.carried<0||balanced(s))return
  let old=s.mass.indexOf(i)
  if(old!==-1)b.mass[old]=s.mass[s.carried]
  b.mass[s.carried]=i;b.carried=-1;break}
 case 'mask':case 'flip':
  if(s.glass>=2||!s.opened[1])return
  let v=s.mask[i]
  b.mask[i]=name==='flip'?mod(-v,4)+(v<4?4:0):mod(v+n,4)+(v>=4?4:0)
  if(panes(b.mask).join()===panes(patterns[s.glass]).join())b.glass++
  break
 case 'pawl':
  if(!(i?s.glass===2:balanced(s))||s.pawl[i])return
  b.pawl[i]=1;break
 case 'pin':
  if(!s.pawl.every(Boolean)||woven(s))return
  if(s.thread.includes(i))b.thread=s.thread.slice(0,Math.max(1,s.thread.indexOf(i)+Number(s.thread.at(-1)!==i)))
  else if(extend(s.thread,i))b.thread.push(i)
  break
 case 'folio':
  if(!woven(s)||s.folio)return
  b.folio=1;break
 case 'cast':
  if(!s.folio||shaded(s))return
  b.city[i]+=n
  if(Math.abs(b.city[i])>(i===4?2:3))return
  break
 case 'handle':
  if(!shaded(s)||s.pull[i])return
  b.pull[i]=1;break
 case 'roll':
  if(!s.pull[0]||landed(s))return
  b.die=roll(s.die,i);if(!b.die)return
  break
 case 'reflector':
  if(!s.pull[1]||lit(s))return
  b.mirror=reflect(s.mirror,i);break
 case 'drum':
  if(!lit(s)||!landed(s)||s.canon||i===0)return
  b.drum[i]=mod(s.drum[i]+n,12);break
 case 'play':
  if(!lit(s)||!landed(s)||!aligned(s.drum))return
  b.canon++;break
 case 'note':
  if(!s.canon||s.music.length===6)return
  b.music=s.music.concat(i)
  while(!b.music.every((v,j)=>melody[j]===v))b.music.shift()
  if(!b.music.length&&!s.music.length)return b
  break
 case 'pendant':
  if(s.music.length<6||s.lid)return
  b.lid=1;break
 case 'fin':
  if(!s.lid||s.fin[i])return
  b.fin[i]=1;break
 case 'slide':
  if(!s.fin.every(Boolean)||clear(s.cams))return
  b.cams=slide(s.cams,i,n);if(!b.cams)return
  break
 case 'split':
  if(!clear(s.cams)||s.doors)return
  b.doors=1;break
 case 'orbit':
  if(!s.doors||sorted(s))return
  b.planets=turn(s.planets,i,n);break
 case 'sun':
  if(!sorted(s)||s.rise)return
  b.rise=1;break
 case 'beam':
  if(!s.rise)return
  b.angle[i]+=n
  if(Math.abs(b.angle[i])>4)return
  if(b.angle.join()==='0,-3')b.wing[0]=1
  if(b.angle.join()==='3,0')b.wing[1]=1
  break
 case 'dawn':
  if(!s.rise||!ready(s))return
  b.final=1;break
 default:return
 }
 return JSON.stringify(b)===JSON.stringify(s)?undefined:b
}
