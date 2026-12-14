import {P,T,mix,clamp,canvas} from './engine'
import city from './city.mjs'
const {floor,depth,delta,marks,flats}=city
let scrim,paper,last
const W=1536,H=692,scale=W/6.744
function point(x,y){return [x*scale+W/2,H-(y-.074)*scale]}
function disc(c,x,y,r){c.beginPath();c.arc(x,y,r,0,Math.PI*2);c.fill()}
function prepare(){
 paper=document.createElement('canvas');paper.width=W;paper.height=H
 let c=paper.getContext('2d')
 const g=c.createRadialGradient(W/2,H*1.09,5,W/2,H*.99,W*.69)
 g.addColorStop(0,'#fff097');g.addColorStop(.37,'#fead53');g.addColorStop(.72,'#e15b41');g.addColorStop(1,'#64234a')
 c.fillStyle=g;c.fillRect(0,0,W,H)
 c.strokeStyle='rgba(250,189,111,.65)';c.lineWidth=3
 for(let j=0;j<89;j++){
  let a=j*Math.PI/88
  c.beginPath();c.moveTo(W/2,H+40);c.lineTo(W/2+Math.cos(a)*1700,H+40-Math.sin(a)*1700);c.stroke()
 }
 c.strokeStyle='#edb960';c.lineWidth=5;c.strokeRect(6,6,W-12,H-12)
 c.lineWidth=2;c.strokeRect(14,14,W-28,H-28)
 let seed=42
 function random(){return (seed=seed*16807%2147483647)/2147483647}
 c.fillStyle='#ffffbd'
 for(let j=0;j<363;j++)disc(c,random()*W,random()*H,random()**2*2.2+.5)
 let data=c.getImageData(0,0,W,H)
 for(let j=0;j<W*H;j++){
  let n=random()*19-9.5
  for(let i=0;i<3;i++)data.data[j*4+i]+=n
 }
 c.putImageData(data,0,0)
 const map=canvas(W,H,()=>{})
 scrim=new T.Mesh(new T.PlaneGeometry(6.744,3.036),new T.MeshBasicMaterial({map}))
 scrim.position.set(0,1.592,.093)
 P.stage.add(scrim)
}
export function castCity(v,progress){
 const q=Math.PI/2,f=progress,cl=clamp
 const pulse=(a,b)=>{let t=cl((f-a)/(b-a),0,1);return t*t*(3-2*t)}
 if(!scrim)prepare()
 P.folio.rotation.x=q*pulse(0,.572)
 P.wick.position.x=v[4]*delta[4]
 P.wick.position.z=-.067+.139*pulse(.78,.97)
 let phi=[]
 for(let i=0;i<4;i++){
  let a=P['scenery'+i]
  a.position.x=v[i]*delta[i]
  phi.push(q*pulse(.50+.073*i,.767+.073*i))
  a.rotation.x=Math.PI-phi[i]
  for(let d of [-1,1])P['scalePin'+i+'_'+d].position.x=.063*v[i]
 }
 scrim.visible=f>.011
 if(!scrim.visible)return
 let id=v.join(',')+'/'+f
 if(last===id)return
 last=id
 const c=scrim.material.map.image.getContext('2d')
 c.drawImage(paper,0,0)
 let sx=P.wick.position.x,sy=.337,pattern=new Path2D()
 for(let i=0;i<4;i++){
  for(let poly of flats[i]){
   let path=new Path2D()
   for(let [x,h] of poly){
    let k=3.433/(3-depth[i]-h*Math.cos(phi[i]))
    path.lineTo(...point(sx+(x+delta[i]*v[i]-sx)*k,sy+(floor[i]+h*Math.sin(phi[i])-sy)*k))
   }
   path.closePath();pattern.addPath(path)
  }
 }
 c.fillStyle='#261736'
 c.shadowColor='#291235';c.shadowBlur=7
 c.fill(pattern)
 c.shadowBlur=0
 for(let [x,y,night] of marks){
  let [a,b]=point(x,y),dark=c.isPointInPath(pattern,a,b),ok=!!night===dark
  c.save();c.translate(a,b)
  c.fillStyle='#4b1627';disc(c,0,0,27)
  c.fillStyle='#d79b53';disc(c,0,0,24)
  c.fillStyle=night?'#270f41':'#8f2518';disc(c,0,0,21)
  c.fillStyle=ok?'#fffde3':'#c0865a'
  if(ok){c.shadowColor=night?'#65fff7':'#ffe25f';c.shadowBlur=19}
  if(night){
   c.beginPath()
   c.arc(0,0,15,.9,Math.PI*2-.9)
   c.bezierCurveTo(-9,-11,-9,11,9.4,11.8)
   c.fill()
  }else{
   c.beginPath()
   for(let j=0;j<16;j++){
    let r=j%2?9:17;c.lineTo(r*Math.sin(j*Math.PI/8),r*Math.cos(j*Math.PI/8))
   }
   c.fill()
  }
  if(ok){c.strokeStyle=night?'#80fff1':'#fff5a6';c.lineWidth=3;c.beginPath();c.arc(0,0,25,0,Math.PI*2);c.stroke()}
  c.restore()
 }
 c.fillStyle='rgba(9,10,38,'+(1-.96*pulse(.66,1))+')';c.fillRect(0,0,W,H)
 scrim.material.map.needsUpdate=true
}
