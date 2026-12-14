import ratios from './train.json' with {type:'json'}
import {P} from './engine'
import {teeth,train} from './rules'
const H=Math.PI/2
export const height=[.508,.64,.804,.653]
export function place(j){
 let n='panel'+j,o=P[n],a=j*H+H/2
 o.position.set(4.52*Math.sin(a),-4.52*Math.cos(a),height[j]+.008)
 o.rotation.set(Math.PI,0,a,'ZYX')
}
export function mesh(s,j,o){
 let ax=s.gears[j]
 if(ax>0){
  P['stud'+ax].add(o)
  o.position.set(0,0,.022)
  o.rotation.z=ratios[ax][3]
 }
 o.visible=ax!==-1
}
export function wheelIcon(j){
 let k=teeth[j],path=[],r=k*.655
 for(let i=0;i<k;i++)for(let [p,u] of [[-.45,-1],[-.31,-1],[-.13,1],[.13,1],[.31,-1]]){
  let a=(i+p)*Math.PI*2/k
  path.push((20+(r+u)*Math.cos(a)).toFixed(2)+','+(28+(r+u)*Math.sin(a)).toFixed(2))
 }
 return '<polygon points="'+path.join(' ')+'"/><circle cx="20" cy="28" r="'+(r-2.6)+'"/><circle cx="20" cy="28" r="2"/><path d="M20 '+(28-r+2.6)+'v'+(2*r-5.2)+'M'+(20-r+2.6)+' 28h'+(2*r-5.2)+'"/>'
}
export function engage(s,t){
 for(let i=0;i<6;i++){
  let j=s.gears.indexOf(i)
  if(j===-1&&i!==0&&i!==5)continue
  let o=P[j>=0?'cog'+j:'fixed'+i]
  o.rotation.z=ratios[i][3]+(i%2?-1:1)*t*Math.PI*2*24/train[i]
 }
 for(let i=0;i<4;i++)P['catch'+i].rotation.z=(i+t)*H
}
