import {all,tips,order,wrap,mazeHelp,goal,gap,light,song,code} from './rules'
const colour=['green','red','ivory','violet'],sign=['cross','triangle','square','star'],floral=['red','blue','white','violet']
export function advice(s,exam,item,face,ready){
 if(s.win)return ['The cabinet is yours to turn. The pause menu holds a last view of its construction.']
 if(exam){
  if(exam.startsWith('cog'))return ['The wheels share a tooth spacing. Compare their diameters.','Seat this wheel on a vacant axle on the square roof.']
  if(exam==='fork')return ['Drag the pin to turn it. Look at the distance between its points.','Return with the curved arrow. Select the pin, then touch a fitting with twin holes.']
  if(exam==='grille')return ['The empty cells are as carefully made as the full ones.','Find a matching frame with a star at one corner.']
  let j=+exam.at(-1)
  if(!s.boots[j])return ['Not everything on this column is fixed.','Turn it to look beneath the foot.','Touch the small ridged cap on the bottom.']
  return ['That section is made to transmit a turn.','Use the curved arrow to put it down. With the column selected, touch the '+sign[tips[j]]+' recess at the base of an instrument.']
 }
 if(!s.pin)return ['Four columns. One small difference.','Follow the fluting under each jewel.','Pull the little gold loop below the green jewel between the red and blue flowers.']
 if(!s.free)return ['Where would a watchmaker use two points together?','Drag downwards to see the top. Look near the meeting of the wings.','Select the pin on the right, then press the two holes in the centre of the moth.']
 if(!s.crown){
  if(s.bloom.length<4){
   let right=s.bloom.every((j,i)=>j===order[i])
   return ['Look beneath the wings. The four flowers have companions below.','Count the pearls under each little flower. Press the large blossoms around the cabinet in that order. A wrong set of four releases them all.',right?'The next large flower is '+floral[order[s.bloom.length]]+'.':'Finish this set of four to reset. Start again with the blue flower.']
  }
  if(!all(s.dogs))return ['Something on the rim is free now.','Swing all four red catches away from the lid.']
  return ['The crown can now be lifted by its centre.']
 }
 if(!s.collar){
  if(all(s.bolts))return ['All four tongues are clear. Try the hub.']
  let i=s.bolts.findIndex(x=>!x),k=s.rot.findIndex((_,k)=>!gap(s.rot,i,k))
  return ['Track a single arrow inwards. Where does the brass hit a wall?','Drag each band until a cut runs from a bolt to the hub. Start at the outside, as a larger band drives its neighbour. Press that bolt and repeat.',k<0?'A straight path is open. Press the arrow next to the '+floral[i]+' side.':'For the '+floral[i]+' side, align a gap in the '+['outer','middle','inner'][k]+' ring with its arrow.']
 }
 if(!s.frame){
  if(all(s.away)){
   if(s.drive)return ['The four catches turned. Lift the square framework by its rim.']
   if(s.gears.some(x=>x===0))return ['The instruments on the table have another side.','Pull back with Space. Look at the back of each instrument.','Take the brass wheel from the middle of each one.']
   if(s.gears.includes(-1))return ['Look at the space left by the lattice.','Select a wheel and touch an empty spindle. All six wheels need to mesh. You can lift a misplaced wheel out again.','From the red stone, fit the second largest, the smallest, the largest and then the last wheel.']
   return ['Press the red wheel to send the motion through the train.']
  }
  if(!s.doors.some(Boolean))return ['Follow the barrel hinges down at the plinth.','Pull any curved panel outwards.']
  if(s.away[face]||!s.doors[face])face=s.doors.findIndex((v,i)=>v&&!s.away[i])
  if(face<0)return ['Unfold another curved wall.']
  if(s.done[face])return ['The two pins have withdrawn. Pull the little handle above the instrument.']
  if(!s.wound[face]){
   let j=tips.indexOf(face)
   return ['What looks like a support might have a second use.','Lift a corner column. Inspect its base. Select a loose part twice to see it up close.',!s.posts[j]?'Try the column with the '+colour[j]+' stone.':!s.boots[j]?'Examine the '+colour[j]+' column and unscrew its bottom cap.':'Select the '+colour[j]+' column, then the '+sign[face]+' socket.']
  }
  if(face===0){
   let lit=light(s.tree)
   let i=s.tree.findIndex((x,k)=>k!==13&&wrap(x,[2,7,8,11].includes(k)?2:4))
   return ['The green jewel feeds the branches. Every flower needs sap.','Turn the discs to join the lines. No branch should point into a blank edge.',i>=0?'Try turning the disc in row '+(1+Math.floor(i/4))+', column '+(i%4+1)+' one click.':lit.size+' connections are lit.']
  }
  if(face===1)return ['The beetles have different weights. Those spots matter.','Choose a beetle, then a peg. Each spot counts once for every step from the middle. Equal totals will level the arm.','One arrangement, from left to right, is one spot, four spots, empty, two spots, empty, three spots.']
  if(face===2){
   if(s.grille!==2)return ['The grid was designed to be partly covered.','Look above the instruments for a pattern with the same proportions.',s.grille?'Select the lattice and touch the symbol grid.':'Lift the rectangular lattice on the roof.']
   return ['Look at the pearls in the empty frames.','Match the three exposed marks to the rollers in order of pearl count.','The rollers read eye, star, square from left to right.']
  }
  return [ready?'Echo the last phrase on the hanging reeds.':'Press the small brass wheel below the pinned drum to hear the phrase.','Watch which reeds move. The wheel will repeat the tune whenever you like.','From the left, the taps are '+song[s.round].map(k=>k+1).join(' · ')+'.']
 }
 if(!s.guide){
  if(s.cell===goal)return ['The traveller has found its stop. Lift the rail.']
  let d=mazeHelp(s.cell)-s.cell
  return ['Follow the ivory lines. The ruby must reach the chevron near the foot on the other side.','Turn the cylinder beneath the ruby. Slide the ruby up or down a vertical cut. The arrow keys also follow the path.','From this junction, use the '+(d===12?'down':d===-12?'up':wrap(d)===1?'right':'left')+' arrow.']
 }
 if(!s.skin)return ['Lift the cylindrical sleeve.']
 if(!s.top)return ['There is a familiar fastening at the top.','Select the twin pin again and fit it to the top.']
 return ['Notice how the petals overlap.','Start with the green outer petals. Then ease out the red ones between them.']
}
