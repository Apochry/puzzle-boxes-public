const rules=await import('./rules.js')
let {order,tips,song,code,gap,geared,mazeHelp,goal,hook}=rules
let switches=[],s=rules.fresh()
for(let i=0;i<4;i++){
 let ops=[]
 for(let k=0;k<3;k++){
  let n=0
  while(!gap(s.rot,i,k)){s.rot=geared(s.rot,k,1);n++}
  if(n)ops.push([k,n])
 }
 switches.push(ops)
}
let directions=[]
for(let i=0;i!==goal;){
 let j=mazeHelp(i),d=j-i;directions.push(Math.abs(d)===11?-Math.sign(d):d);i=j
}
let trace=await page.evaluate(({order,tips,song,code,switches,directions,hook})=>{
 window.skip=true
 let {P,cam,s,hit,tap,side,top,fit,p,see,load,settle,choose,put}=test
 let H=Math.PI/2,history=[],section=0
 function check(a,b){if(!a)throw new Error('check '+section+' '+b)}
 function saved(){return JSON.parse(localStorage.getItem('glasswing.cabinet.1'))}
 function log(k){section=k;console.log('Verified checkpoint '+k)}
 function press(n,x=0,y=0,z=0,dx=0,dy=0,turn=1){
  let [u,v]=p(n,x,y,z),r=hit(u,v)
  if(!r||!r.names.includes(n)||u<0||u>innerWidth||v<0||v>innerHeight)throw Error('Occlusion at '+n+' '+(r?.names[0]||'air')+' '+Math.floor(u)+','+Math.floor(v))
  history.push([n,u,v]);tap(r,dx,dy,turn);settle()
 }
 let pick=(n)=>{choose(n);settle()}
 document.getElementById('start').click();settle()
 press('fork',0,.603,.025);check(s().pin,'pin')
 top(5.1);settle();press('lock',0,0,.193);check(s().free,'lock')
 for(let j of [0,0,0,0,...order]){side(j);settle();press('button'+j,0,0,.183)}
 check(s().bloom.length===4,'flowers')
 for(let j=0;j<4;j++)press('dog'+j,0,.17,.323)
 press('lock',0,0,.183)
 check(s().crown,'lid');log(1)
 for(let j=0;j<4;j++){
  for(let [k,t] of switches[j]){
   let r=[2.107,1.642,1.177][k]
   press('ring'+k,r*Math.sin(Math.PI/12),r*Math.cos(Math.PI/12),.335,0,0,t)
  }
  press('bolt'+j,0,-2.617,.341)
  check(s().bolts[j],'bolt')
 }
 press('hub',0,0,.161);check(s().collar,'collar');log(2)
 for(let j=0;j<4;j++){
  side(j);settle();press('button'+j,0,0,.122)
  check(s().doors[j],'door')
 }
 for(let j=0;j<4;j++){
  see({a:j*H+H/2,h:.199,y:2.439,z:2.956,size:4.407})
  press('post'+j,.033,0,1.5)
  check(test.exam()==='post'+j,'inspect')
  see({a:0,h:-1.43})
  press('boot'+j,0,0,-.15);check(s().boots[j],'boot')
  put();settle()
  let i=tips[j]
  side(i);settle();press('socket'+i,0,0,.024)
  check(s().wound[i],'socket')
 }
 log(3)
 top(3.98,5.119);settle();press('grille',.23,0,.045)
 side(2);settle();press('panel2',0,1.773,.25);check(s().grille===2,'mount')
 for(let i=0;i<3;i++){
  for(let j=0,k=(code[i]+6-s().dial[i])%6;j<k;j++)
   press('dial'+i,0,0,0)
 }
 check(s().done[2],'rollers');press('hold2',0,0,.172);log(4)
 side(0);settle()
 let tree=[...s().tree]
 for(let i=0;i<16;i++)for(let j=tree[i];j>0&&j<4;j++)press('sap'+i,0,0,.051)
 check(s().done[0],'flow');press('hold0',0,0,.171)
 log(5)
 side(1);settle()
 for(let [j,pos] of [-3,1,3,-2].entries()){
  if(s().bugs[j]===pos)continue
  press('bug'+j,0,-.32,.11);press('peg'+hook.indexOf(pos),0,0,.162)
 }
 check(s().done[1],'scale');press('hold1',0,0,.171)
 log(6)
 side(3);settle()
 press('music',0,0,.159)
 for(let a of song)for(let i of a)press('reed'+i,0,-.41,.059)
 check(s().done[3],'music');press('hold3',0,0,.171)
 check(s().away.every(Boolean),'extraction')
 for(let j of [2,1,3,0]){
  see({a:j*H+H/2,h:1.459,y:.544,z:5.877,size:4.42});press('cog'+j,.04,0,.05)
  check(test.selected()==='cog'+j,'picked')
  top(3.897,4.839);settle();press('stud'+[4,3,2,1][j],0,0,.088)
  check(s().gears[j]>0,'install')
 }
 press('fixed0',0,0,.071)
 check(s().drive,'drive')
 top(3.926,5.2);settle();press('canopy',0,1.325,3.960)
 check(s().frame,'canopy')
 log(7)
 see({a:0,h:.095})
 for(let d of directions){
  let cell=s().cell
  let pt=p('runner',0,0,.054),r=hit(...pt)
  if(!r?.names.includes('runner'))console.log(test.view(),P.runner.position,P.guide.position,P.runner.visible,P.guide.visible,r?.names,r?.x,r?.y,r?.z)
  press('runner',0,0,.054,Math.abs(d)<2?-d*50:0,Math.abs(d)>1?d*5:0)
  check(s().cell!==cell,'track')
 }
 press('runner',0,0,.048);check(s().guide,'guide')
 see({a:0,h:.215});press('shell',0,-1.237,2.28)
 check(s().skin,'skin');log(8)
 top(3.6,3.041);settle();pick('fork');press('bud',0,0,.129)
 check(s().top,'bud')
 for(let j of [0,2,4,6,1,3,5,7]){
  see({a:j*H/2,h:.31,size:5.521,y:2.49,z:0});press('jewel'+j,0,0,.061)
  check(s().petals[j],'petal')
 }
 check(s().win&&saved().win,'finish')
 log(9)
 window.skip=false
 see({a:.395,h:.36,y:2.47,z:0,size:6.8})
 return history
},{order,tips,song,code,switches,directions,hook})
console.log('Verified '+trace.length+' actions')
await page.reload()
await page.waitForFunction(()=>!!window.test)
console.log('End save restored',await page.evaluate(()=>test.s().win))
