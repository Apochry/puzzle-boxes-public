import * as R from './logic.mjs'
const name=i=>(i<4?'upper':'lower')+' '+['left','middle left','middle right','right'][i%4]
const face=d=>d===-1?'left':'right'
const heading=['north','northeast','east','southeast','south','southwest','west','northwest']
const ordinal=['first','second','third','fourth','fifth','sixth','seventh']
function many(n){return n===1?'once':n===2?'twice':n+' times'}
export function guide(s,f,id){
 let k=R.stage(s)
 switch(k){
 case 'tide':{
  let j=R.planTide(s)[0]
  return [['There is a boat on the front. Where could it land?',
    'The gold rails have to meet. Tap a hanging medal to raise it, and watch the one with the same design.',
    j?'Tap the '+ordinal[j-1]+' hanging medal from the left once.':'Tap the red boat. The next rail is level.'],'tide']
 }
 case 'drawer':return s.drawer?[['Look inside the drawer.','Take both instruments from their velvet beds.'],'tools']:[['Listen for the catch below the painting.','Pull the drawer by its dark handle.'],'tide']
 case 'carp':{
  let j=s.dots[0]===6?1:0,which=j?'right':'left'
  if(!s.dots[1]&&f!=='rear'&&f!=='bolt')return [['Look for another painting on the far side.','Turn the box to the two carp. Use the round glass on their eyes.'],'rear']
  return [['The fish have strange eyes. Try looking through a different kind of glass.',
   'Select the lens. Scan from each eye, tapping the pearls in the direction of the glowing arrows.',
   (s.dots[j]?'Follow the next arrow from the last lit pearl':'Tap the large ringed eye')+' on the '+which+' panel. Revisit the last pearl to undo.'],'rear']
 }
 case 'bolt':{
  let [j,n]=R.planBlocks(s.blocks)[0],p=R.pieces[j],v=s.blocks[j]
  return [['Find the keeper for the red bolt.',
   'Drag the tiles lengthwise. The bolt must reach the opening on the right.',
   'From the upper left, count to row '+(1+(p[0]?v:p[1]))+', column '+(1+(p[0]?p[1]:v))+'. Slide that tile '+(p[0]?(n<v?'up':'down'):(n<v?'left':'right'))+' '+Math.abs(n-v)+' space'+(Math.abs(n-v)===1?'':'s')+'.'],'bolt']
 }
 case 'locks':{
  let east=s.released[0]||(!s.released[1]&&['river','right'].includes(f))
  if(east?R.crossed(s):R.painted(s))return [['Look closely at the brass arms.','Pull down the red catch under the forward pivot on the '+(east?'right':'left')+' end.'],east?'right':'left']
  if(!east){
   let i=s.ring.findIndex(x=>R.mod(x,8)!==0)
   return [['Look at the round painting on the left end.','Put the bird back together. The beak points right, a little above the horizon.',
    'Tap the '+['centre disc','middle ring','outer ring'][i]+' '+many(R.mod(-s.ring[i],8))+'.'],'crane']
  }
  let i=R.planFish(s.shoal)?.[0]
  return [['The fish on the right end face one another. Notice the colours beyond them.',
    'Exchange the two schools. Each can swim ahead one place or leap over a single fish of the opposite colour. The curved arrow takes back a move.',
    i===undefined?'Use the curved arrow to undo a move.':'Tap the fish on the '+ordinal[s.shoal[i]]+' stone from the left. Count the empty place too.'],'river']
 }
 case 'sight':return [['Look along the new sight on the crest of the box.','Drag the view to bring a bright blue star into the brass ring, then let go.','Bring each turquoise jewel through the crosshairs. You can also use the arrow keys or tap near a jewel to nudge the view.'],'sight']
 case 'drive':case 'jack':{
  let d=s.drive||(f==='left'?-1:1)
  return [[k==='jack'?'The little stage needs power.':'Both ends are free. How does the lid move?',
   !s.drive?'Find the square socket on the arm above a red catch.':'The winding key is still in the '+face(d)+' side.',
   !s.drive?'Choose the winding key, then tap the square socket on the '+face(d)+' end.':'Drag the wooden knob around or tap it for each quarter turn.'],face(d)]
 }
 case 'junk':return [['One piece on the front has a second life.','Take the red boat from the end of the gold track.'],'tide']
 case 'map':{
  if(s.harbor<0)return [['Look for the red silhouette in the island chain.','Select the boat and place it in the lower left port.'],'map']
  let [i,q]=R.planMap(s)[0],u=R.mod(q-s.angles[i],4)
  return [['Visit all four lanterns, then the red gate.',
   'Tap an empty island near its edge to turn it. Drag the boat to a neighbour along joined channels, or tap the destination in the centre.',
   u?'Tap the edge of the '+name(i)+' island '+many(u)+'.':'Drag the boat one stop to the '+name(i)+' island.'],'map']
 }
 case 'split':return [['Look just beyond the eight circles.','Pull the red tab between the islands on the '+(s.bails[0]?'right':'left')+' edge.'],'map']
 case 'stars':{
  let i=s.stars.findIndex((v,i)=>R.mod(v,8)!==R.directions[i])
  return [['There is another side to the moon.','Tap the crescent above the wooden shutter. Use the lens on the star charts, then match their symbols to the four dials.',
   'The '+['shell','flower','feather','leaves'][i]+' should point '+heading[R.directions[i]]+'. Tap its dial '+many(R.mod(R.directions[i]-s.stars[i],8))+'.'],'lower']
 }
 case 'reed':return [['The four needles are in place.','Roll back the wooden shutter by its brass grip.'],'lower']
 case 'end':return [['The tide clock is running. Explore the moving instrument from any angle.'],'end']
 }
}

