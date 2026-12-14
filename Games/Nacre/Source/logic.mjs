// All decisions and solvers use the same legal moves. No player history is required.
export const mod=(x,n)=>(x%n+n)%n, turn=(x)=>mod(x+4,8)-4
export const pair=[-1,4,6,5,1,3,2,-1],directions=[3,6,1,5]
export const pieces=[[0,2,2,0],[1,4,2,2],[0,4,3,2],[0,1,2,0],[1,3,2,1],[1,5,2,1],[1,2,2,2],[1,5,2,3],[1,1,2,3],[0,0,3,2]]
export const paths=[3,5,7,3,3,7,7,3], beacons=[0,3,5,2]
export const next=(a,index,b)=>a.map((x,i)=>i===index?b:x)
export const begin=()=>({
 v:1, tide:[1,0,3,1,2,3,0,2],ship:0,drawer:false,loupe:false,key:false,boat:false,
 dots:[0,0],blocks:pieces.map(p=>p[3]),ring:[5,2,7],shoal:[0,1,2,4,5,6],undo:[],released:[false,false],
 fix:0,drive:0,lid:0,harbor:-1,angles:[2,1,3,2,0,1,2,3],heading:1,lamps:0,bails:[false,false],
 stars:[0,0,0,0],shutter:false,jack:0
})
export const dock=s=>s.ship===7
export const traced=s=>s.dots[0]===6&&s.dots[1]===7
export const escaped=s=>s.blocks[0]===4
export const painted=s=>s.ring.every(r=>mod(r,8)===0)
export const crossed=s=>s.shoal.every((p,i)=>i<3?p>=4:p<=2)
export const raised=s=>s.released.every(Boolean)
export const ready=s=>raised(s)&&s.fix===7
export const moored=s=>s.harbor===7&&s.lamps===15
export const spread=s=>s.bails.every(Boolean)
export const guided=s=>s.stars.every((d,i)=>mod(d,8)===directions[i])
export const over=s=>s.jack===1
export function stage(s){
 if(!dock(s))return 'tide'
 if(!s.key||!s.loupe)return 'drawer'
 if(!traced(s))return 'carp'
 if(!escaped(s))return 'bolt'
 if(!raised(s))return 'locks'
 if(!ready(s))return 'sight'
 if(s.lid!==1)return 'drive'
 if(!s.boat)return 'junk'
 if(!moored(s))return 'map'
 if(!spread(s))return 'split'
 if(!guided(s))return 'stars'
 if(!s.shutter)return 'reed'
 if(!over(s))return 'jack'
 return 'end'
}
function bfs(start,success,moves,key=x=>x.join('')){
 let todo=[[start,[]]],seen=new Set([key(start)])
 for(let idx=0;idx<todo.length;idx++){
  let [v,path]=todo[idx]
  if(success(v))return path
  for(let [state,action] of moves(v)){
   let k=key(state)
   if(seen.has(k))continue
   seen.add(k);todo.push([state,path.concat([action])])
  }
 }
 return null
}
export function bar(a,i,steps=null){
 let j=pair[i]
 if(!(j>0))return a
 let lo=Math.max(a[i]+a[j]-3,0),hi=Math.min(3,a[i]+a[j])
 let v=steps==null?(a[i]===hi?lo:a[i]+1):Math.min(hi,Math.max(lo,a[i]+steps))
 return next(next(a,i,v),j,a[i]+a[j]-v)
}
export function planTide(s){
 return bfs([s.ship,...s.tide],v=>v[0]===7,function*([p,...t]){
  if(t[p]===t[p+1])yield [[p+1,...t],0]
  for(let j=1;j<7;j++)yield [[p,...bar(t,j)],j]
 })
}
const mask=pieces.map(([axis,r,n])=>Array.from({length:(axis?6:7)-n},(_,t)=>{
 let v=0;for(let i=t;i<t+n;i++)v|=1<<(axis?6*i+r:6*r+i)
 return v
}))
export function center(index,t){
 const [axis,r,n]=pieces[index];let a=t+(n-1)/2
 return [((axis?r:a)-2.5)*.467,(2-(axis?a:r))*.467]
}
export function reach(v,i){
 let busy=0,l=v[i],h=l
 v.forEach((x,j)=>{if(j!==i)busy|=mask[j][x]})
 while(l>0&&!(busy&mask[i][l-1]))l--
 while(h+1<mask[i].length&&!(busy&mask[i][h+1]))h++
 return [l,h]
}
export function planBlocks(start){
 return bfs(start,v=>v[0]===4,function*(v){
  for(let i=0;i<v.length;i++){
   let [l,h]=reach(v,i)
   for(let j=l;j<=h;j++)if(j!==v[i])yield [next(v,i,j),[i,j]]
  }
 })
}
export function swim(v,i){
 const dir=i<3?1:-1
 let q=v[i]+dir,j=v.indexOf(q)
 if(j!==-1){
  if((i<3)===(j<3))return -1
  q+=dir
 }
 return q>=0&&q<7&&!v.includes(q)?q:-1
}
export function planFish(v){
 return bfs(v,a=>crossed({shoal:a}),function*(a){
  for(let i=0;i<6;i++){let b=swim(a,i);if(b!==-1)yield [next(a,i,b),i]}
 })
}
export function channel(i,d,q){return !!(paths[i]&(1<<mod(d-q,4)))}
export function bearing(i,j){
 if(i===j-4)return 2
 if(i===j+4)return 0
 if(i>>2!==j>>2)return -1
 if(i===j-1)return 1
 if(i===j+1)return 3
 return -1
}
export function connected(i,j,a){
 let d=bearing(i,j)
 return d>=0&&channel(i,d,a[i])&&channel(j,d+2,a[j])
}
export function flame(j){return beacons.includes(j)?1<<beacons.indexOf(j):0}
export function planMap(s){
 let state=[s.harbor,mod(s.angles[s.harbor],4),s.lamps]
 return bfs(state,([i,q,l])=>i===7&&l===15,function*([i,q,l]){
  for(let j=0;j<8;j++){
   let d=bearing(i,j)
   if(d===-1||!channel(i,d,q))continue
   for(let r=0;r<4;r++){
    let u=mod(s.angles[j]+r,4)
    if(channel(j,d+2,u))yield [[j,u,l|flame(j)],[j,u]]
   }
  }
 },a=>a.join(':'))
}

