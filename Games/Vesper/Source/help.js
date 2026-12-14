await page.waitForSelector('#veil',{state:'hidden'})
const {states}=require('./sequence.json')
let q=await page.evaluate(s=>{
 window.manual=window.skip=true;test.stateAt(s,'free')
 let clicks=0,errors=[]
 while(!test.s.final&&clicks<275){
  const clue=document.getElementById('clue'),more=document.getElementById('more'),marker=document.getElementById('mark')
  document.getElementById('ask').click();more.click();test.settle();more.click();test.settle()
  let a=test.hint.action
  if(!a||marker.hidden)return ['No marker',clicks,test.focus,test.hint]
  let x=parseFloat(marker.style.left),y=parseFloat(marker.style.top)
  let found=document.elementFromPoint(x,y),hit=test.hit(test.s,test.focus,x,y)
  if(found?.id!=='world'||!hit||hit.i!==a.i||hit.name!==a.name)errors.push([clicks,test.focus,found?.id,x,y,hit?.name,a.name])
  if(!test.act(a))return ['Cannot perform',clicks,test.focus,test.hint]
  test.settle()
  clicks++
 }
 return [clicks,errors,test.R.stage(test.s)]
},states.front)
console.log(JSON.stringify(q))
