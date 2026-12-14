(()=>{
 const games={
  glasswing:{title:'Glasswing',file:'cabinet.js',model:'case.bin',room:'room.png',key:'glasswing.cabinet.1'},
  nacre:{title:'Nacre',file:'tide.js',model:'tide.bin',room:'sea.png',key:'nacreMoonrise.session'},
  vesper:{title:'Vesper',file:'vesper.js',model:'sunbird.bin',room:'palace.png',key:'vesper.sunbird.session'},
  rime:{title:'Rime',file:'rime.js',model:'rime.bin',room:'winter.png',key:'rime.alpine.session'},
  ember:{title:'Ember',file:'ember.js',model:'ember.bin',room:'autumn.png',key:'ember.lantern.session'}
 }
 const gameFor=url=>new URL(url,location.href).searchParams.get('box')
 const cards=document.querySelectorAll('.box')
 function labels(){
  for(const card of cards){
   const g=games[gameFor(card.href)]
   try{
    const s=JSON.parse(localStorage.getItem(g.key))
    card.querySelector('.enter').textContent=(g===games.vesper?s?.v===3:s?.v===1||s?.doors?.length===4)?'Continue':'Play'
   }catch{}
  }
 }
 function open(key,immediate){
  if(!Object.hasOwn(games,key))return
  const g=games[key]
  const template=document.getElementById('play-'+key)
  const element=template.content.cloneNode(true)
  for(const [url,as] of [[g.room,'image'],[g.model,'fetch']]){
   let link=document.createElement('link')
   link.rel='preload';link.href='./'+url;link.as=as
   if(as==='fetch')link.crossOrigin='anonymous'
   document.head.append(link)
  }
  document.title=g.title+' · Puzzle Boxes'
  document.body.replaceChildren(element)
  document.getElementById('cabinet-style').remove()
  const veil=document.getElementById('veil')
  const start=document.getElementById('start')
  if(immediate){
   const ready=new MutationObserver(()=>{
    if(veil.style.opacity!=='0')return
    ready.disconnect()
    start.click()
    document.getElementById('world').focus({preventScroll:true})
   })
   ready.observe(veil,{attributes:true,attributeFilter:['style']})
  }
  const bundle=document.createElement('script')
  bundle.src='./'+g.file+'?v=4'
  bundle.onerror=()=>{document.getElementById('status').textContent='Unable to load '+g.title+'. Please refresh to try again.'}
  document.body.append(bundle)
 }
 for(const card of cards)card.addEventListener('click',e=>{
  if(e.button||e.ctrlKey||e.altKey||e.metaKey||e.shiftKey)return
  e.preventDefault()
  history.pushState(null,'',card.href)
  open(gameFor(card.href),true)
 })
 addEventListener('popstate',()=>location.reload())
 addEventListener('pageshow',labels)
 labels()
 open(gameFor(location.href),false)
})()
