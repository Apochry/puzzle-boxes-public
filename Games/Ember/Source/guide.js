import * as R from './logic.mjs'
import {plan} from './solve.mjs'
const pages={
 round:['The lamplighter must reach the street lamp at the top right of the little town.','Use the arrow buttons beside the paper ribbon, or drag the little figure. Hedges block the way. Every step punches a hole in the ribbon.'],
 carry:['The lantern is lit. The open corner of the cabinet is a little theatre, but it stands in the dark.','Click one of the two iron brackets beside the open corner to hang the lantern there.'],
 shadow:['Each bracket throws the shadows of the blocks onto a different screen. Both shadows must fill the gold outlines at once.','Click a socket to stack a block there, or Alt-click to take one away. There are only twelve blocks, so some stacks must cast both shadows. Move the lantern between the brackets to check each screen.'],
 east:['Something has come unlatched on the right side of the cabinet.','Press the glowing latch between the two doors on the right side.'],
 tally:['Each drum has a column of lights above it, and a number plate below.','The lights above a drum count how many drums show that drum’s own number. Turn the drums until every drum shows exactly as many pips as its column has lights. A column turns green when it agrees.'],
 lid:['The lid has come free.','Click either leaf of the lid to slide it open.'],
 field:['The golden ears hang at many different depths. The scarecrow is pointing somewhere.','Turn the cabinet and look from where the scarecrow points, from well above the field. The ears close up into three numerals for the wheels on the back.'],
 listen:['The shutter beside the town has rolled up. Its music box reads the paper ribbon. The score above the comb is the song it wants.','Pull the red-tipped lever to hear the ribbon. Each lane of the score is an arrow lane of the ribbon. Turn the crank at the end of the ribbon to rewind it and send the lamplighter home.'],
 song:['The score is a walk through the town. Five of its notes have worn away.','Play the score with the arrow buttons, starting from the cottage. The hedges, and the street lamp where every round ends, decide the missing notes.'],
 play:['The ribbon now matches the score.','Pull the red-tipped lever to play the song.'],
 home:['The song has woken the lamp post on the lid.','Hang the lantern back on the lamp post above the field.'],
 end:['The lamplighter’s round is complete.','Use the pause menu to see the finale again.']
}
export function guide(s,f,l){
 let st=R.stage(s),target=R.focus(s)
 if(st==='carry'||st==='shadow')target='theatre'
 if(st==='field')target=l===1?'vantage':'lock'
 if(st==='round'||st==='listen'||st==='song'||st==='play')target='front'
 if(st==='home')target=s.lid?'lamp':'top'
 let action=l===2?plan(s):null
 let words=pages[st][Math.min(l,1)]
 if(st==='listen'&&l&&s.tape.every((d,j)=>d===R.art.song[j]))words='So far the ribbon follows the score. Keep walking.'
 if(action)words=action.k==='rewind'?'The ribbon has left the score. Turn the crank to rewind it.':action.k==='stack'?(action.n<0?'Alt-click here to remove a block.':'Click here to add a block.'):action.k==='dial'?(action.n<0?'Click the lower arrow of this wheel once.':'Click the upper arrow of this wheel once.'):action.k==='drum'?(action.n<0?'Alt-click this drum once.':'Click this drum once.'):'Try the marked part once.'
 return {words,target,action,last:l===2||st==='end'}
}
