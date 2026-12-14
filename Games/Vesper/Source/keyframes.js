// Capture the game's rigid-body transforms for the optional cutaway study.
const fs=require('fs'), {actions}=require('./sequence.json')
await page.waitForSelector('#veil',{state:'hidden'})
const {tracks,screen}=await page.evaluate(actions=>{
 window.manual=window.skip=true
 const {P,pose,R}=test
 let tracks={},s=R.begin(),screen
 s.angle=[0,0]
 let prev={}
 function sample(frame){
  for(let [key,o] of Object.entries(P)){
   if(!o.isGroup||key==='ground')continue
   // Only moving optics, inlays and guide threads need electronic visibility.
   let on=o.visible||!/^(silk|beam[01]_|light\d+bit|sample\d+bit)/.test(key)
   let a=[...o.position,...o.quaternion,...o.scale].map((v,j)=>j>=7&&!on?.000001:+v.toFixed(6))
   let t=prev[key]
   if(t&&a.every((v,j)=>v===t.val[j])){t.last=frame;continue}
   if(!t)tracks[key]=[]
   else if(t.last>t.since)tracks[key].push([t.last,...t.val])
   tracks[key].push([frame,...a]);prev[key]={val:a,since:frame,last:frame}
  }
 }
 pose(s);sample(1)
 function run(start,end,change,name='',i=0){
  const b=s
  s={...s,...change}
  for(let j=start;j<=end;j++){
   pose(s,b,(j-start)/(end-start),{name,i,n:1})
   sample(j)
  }
 }
 run(27,65,{drawer:1})
 run(75,123,{docked:[1,1]})
 run(135,202,{opened:[1,1]})
 run(215,305,{folio:1})
 screen=P.stage.children.find(o=>o.isMesh&&o.material.map?.isCanvasTexture&&o.material.map.image.width===1536).material.map.image.toDataURL()
 run(327,406,{pull:[1,1]})
 run(425,485,{lid:1})
 run(510,560,{fin:[1,1]})
 let u=570
 for(let a of actions.filter(a=>a.name==='slide')){
  run(u,u+4,{cams:R.slide(s.cams,a.i,a.n)})
  u+=5
 }
 run(712,781,{doors:1})
 run(794,845,{rise:1})
 run(848,876,{wing:[1,1]})
 run(880,948,{final:1})
 return {tracks,screen}
},actions)
fs.writeFileSync('motion.json',JSON.stringify(tracks))
fs.writeFileSync('screen.png',Buffer.from(screen.split(',')[1],'base64'))
console.log(Object.keys(tracks).length,'components',Object.values(tracks).filter(t=>t.length>1).length,'in motion')
