import maze from './maze.json' with {type:'json'}
export const order=[1,3,0,2], tips=[2,0,3,1],slots=[[0,5,8],[0,4,9],[0,3,7,10]],song=[[0,3,1],[2,0,4,2],[1,3,0,4,2,1]],code=[5,3,2]
export const all=xs=>xs.every(Boolean), wrap=(i,n=12)=>(i%n+n)%n
export function fresh(){
 let blank=()=>[0,0,0,0]
 return {elapsed:0,pin:0,free:0,bloom:[],dogs:blank(),crown:0,rot:[2,1,3],bolts:blank(),collar:0,doors:blank(),posts:blank(),boots:blank(),wound:blank(),done:blank(),away:blank(),grille:0,
  tree:[2,3,1,1,1,2,2,1,1,3,2,1,3,0,3,1],bugs:[1,-1,2,-3],dial:[1,4,0],round:0,
  gears:blank(),drive:0,frame:0,cell:0,guide:0,skin:0,top:0,petals:Array(8).fill(0),win:0}
}
export function gap(rot,i,k){return slots[k].includes(wrap(6-3*i+rot[k]))}
export function geared(f,k,n){
 let r=f.slice();r[k]+=n
 if(k!==2)r[k+1]-=n
 return r
}
export function torque(bugs){return bugs.reduce((s,x,i)=>s+(i+1)*x,0)}
export const hook=[-3,-2,-1,1,2,3]
const links=[[1,0],[1,2],[1,5],[2,3],[3,7],[4,8],[4,5],[7,11],[8,12],[9,13],[9,10],[10,6],[11,15],[13,12],[13,14],[13,17]]
const ports=Array.from({length:16},(_,i)=>links.filter(e=>e.includes(i)).map(([a,b])=>[-4,1,4,-1].indexOf(a+b-2*i)))
export function light(turn){
 let open=(i,d)=>ports[i].includes(wrap(d-turn[i],4)),seen=new Set([13])
 for(let n of seen)for(let d=0;d<4;d++){
  let k=n+[-4,1,4,-1][d]
  if(k<0||k>15||d===1&&n%4===3||d===3&&n%4===0)continue
  if(open(n,d)&&open(k,d+2))seen.add(k)
 }
 return seen
}
export const goal=66,neighbors=i=>maze.filter(p=>p.includes(i)).map(([a,b])=>a+b-i)
export function nextCell(i,delta){
 let j=Math.abs(delta)==1?i-i%12+wrap(i%12+delta):i+delta
 return neighbors(i).includes(j)?j:i
}
export function mazeHelp(i){
 let path=[goal],seen=new Set(path)
 for(let v of path)for(let j of neighbors(v)){
  if(j===i)return v
  if(!seen.has(j)){seen.add(j);path.push(j)}
 }
}
export function tray(s){
 let list=[]
 if(s.pin&&!s.top)list.push('fork')
 for(let i=0;i<4;i++)if(s.posts[i]&&!s.wound[tips[i]])list.push('post'+i)
 if(s.grille===1)list.push('grille')
 for(let j=0;j<4;j++)if(s.gears[j]===-1)list.push('cog'+j)
 return list
}
export const teeth=[16,24,12,20],train=[16,20,12,24,16,12]
export function fits(gears,which,index){
 if(index<1||index>4||gears.includes(index))return false
 for(let u of [index-1,index+1]){
  let i=gears.indexOf(u)
  if(u!==0&&u!==5&&i<0)continue
  let n=u===0||u===5?train[u]:teeth[i]
  if(n+teeth[which]>train[index]+train[u])return false
 }
 return true
}
