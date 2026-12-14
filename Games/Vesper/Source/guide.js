import * as R from './logic.mjs'
import {advice} from './solve.mjs'
import {focusFor} from './views'
const notes={
 front:['The two gazelles share a compass. Look for the two flowers at sunset.','Each arrow moves both animals one stop along any available track. A dead end lets the other animal travel alone.'],
 pull:['Both animals have reached the garden. What did the little bolt below them do?','Try the long handle below the landscape.'],
 drawer:['Look carefully at the velvet as you lift the discs.','Both discs can leave the drawer. Their impressions show where the little coloured marks belong.'],
 westTop:['The western key is on the roof, between two domes.','The impression in the left half of the drawer gives three directions. Match them on the three rings, keeping the cabinet facing forward.'],
 eastTop:['Look between the eastern domes.','Study the empty right cradle in the drawer. Turn each band of the right key to put its mark at the same compass point.'],
 balance:['Five weights hang from five hooks. Watch the pointer above the hinge.','Select a weight and then a hook. Each side must exert the same pull. Multiply the dots on each weight by the dots above its hook.'],
 spectrum:['Each little plate contributes a single colour to the lantern. Make its nine panes match the smaller window twice.','Turn a plate by tapping it. The divided diamond flips it. The left, middle and right dots of each pane show the contribution of the upper, middle and lower plates.'],
 pawl:['Two spindles hold the night carpet at the back. Its catches carry the sun and moon.','Release the little discs above the left spool and below the right.'],
 loom:['Trace one continuous thread from the sun to the moon, visiting every stud once.','Move to an adjacent stud. Turn at a bent mark, go straight through a bar. Touch an earlier stud to pull the thread back.'],
 folio:['Follow the last click to the upper edge of the carpet.','Pull the three little diamonds above the woven thread.'],
 city:['The lamp makes a second city on the wall. Each sign belongs either to day or to night.','Slide the skyline with the side arrows. Each moon must be in shade, each sun in light. The lamp itself also moves.'],
 extend:['The city withdrew the bolts. Look for something to pull on the front.','Pull each large ring beneath the lanterns in the tower windows.'],
 dice:['A little ivory die must visit the three flowers, then the sun.','Tap a tile to roll. Tap the die to see its sides. On a red tile the top face must match its dots. Opposite faces total seven.'],
 mirrors:['Turn the mirrors to send each ray through its own coloured stones and into the matching socket.','Matching symbols move in pairs. A ray can cross its own path. Keep the two colours separate at the far edge.'],
 score:['Look behind the peacock. The back of the fan plays a melody.','The ruby rim is fixed. Turn the blue and green rings until each of the twelve spokes has one bright bead, then start the player.'],
 bells:['The bird has a voice at the front and a memory at the back.','Play the six symbols around the rear dial on the bells in front. Start at the pointed mark and go clockwise. The gold studs below the bells count correct notes.'],
 pendant:['There is one more ruby waiting above the bells.','Press the central jewel on the bird’s breast.'],
 finial:['The empty settings on the long rails take different coloured pins. Look high on the cabinet.','The front domes carry coloured finials, like the two empty settings. Touch the tip of each spire.'],
 lock:['Withdraw every tongue from the seam. The upright rails move the pins together.','Try the arrows at either end of each rail. Slide a flower towards its own side to withdraw a tongue. Tap the cut metal to return it, or drag either way.'],
 doors:['The join is clear.','Part the panels across the middle of the cabinet.'],
 orbits:['Separate day and night. The two stars belong at the crossings.','Turn either orbit with the arrows near its centre. The tokens on the crossings travel with either ring. Suns go left, moons right.'],
 rise:['Something small sits exactly between the two skies.','Touch the light between the two orbits.'],
 light:['Aim the light at the ruby on each folded wing. Then light the bird’s breast.','The two wheels steer the lamp along different diagonals. Turn one at a time and watch the bright point.'],
 dawn:['The light is back where it began.','Touch the bright pendant once more.'],
 end:['The palace is awake. You can revisit the last movement from the pause menu.']
}
const pos=i=>i>0?'right':'left'
export function guide(s,f,level=0){
 let st=R.stage(s)
 if(f==='west'&&s.opened[0]&&!R.balanced(s))st='balance'
 if(f==='east'&&s.opened[1]&&s.glass<2)st='spectrum'
 if(f==='westTop'&&s.docked[0]&&!s.opened[0]||f==='eastTop'&&s.docked[1]&&!s.opened[1])st=f
 if(f==='mirrors'&&s.pull[1]&&!R.lit(s))st='mirrors'
 if((f==='dice'||f==='oblique')&&s.pull[0]&&!R.landed(s))st='dice'
 let target=focusFor(s,st),list=notes[st]
 if(level<2||st==='end')return {words:list[Math.min(level,list.length-1)],target,last:st==='end'}
 let action=advice(s,st)
 if(!action)return {words:list.at(-1),target,last:true}
 const {i,n,name}=action,dir=n===1?'clockwise':'anticlockwise'
 let tip={
 move:'Press the '+['upper','right','lower','left'][i]+' arrow on the compass.',
 ward:'Turn the '+['outer','middle','inner'][i%3]+' ring one click '+dir+'. Drag along its edge or tap to advance clockwise.',
 mass:'Lift the weight with '+(i+1)+(i?' dots.':' dot.'),
 hook:'Hang it on hook '+(i+1)+' counting from the left.',
 mask:'Turn the '+['top','middle','bottom'][i]+' glass '+dir+' by a quarter turn.',
 flip:'Flip the '+['top','middle','bottom'][i]+' glass with its divided diamond.',
 cast:'Use the '+pos(n)+' arrow '+(i===4?'beside the lamp.':'on row '+(i+1)+' counting from the wall.'),
 handle:'Pull the ring on the '+pos(i)+' tower.',
 pawl:'Turn the catch on the '+pos(i)+' spindle.',
 pin:s.thread.includes(i)?'Take the thread back to this stud.':'Run the thread to this stud.',
 roll:'Roll the die '+({'1':'right','-1':'left','-5':'away from you','5':'towards you'})[i-s.die[0]]+'.',
 drum:'Turn the '+(i===1?'blue':'green')+' ring one place '+dir+'.',
 reflector:'Turn the marked mirror once.',
 slide:i<2?'Nudge the '+pos(i)+' rack '+(n>0?'up.':'down.'):'Move tongue '+(i-1)+' from the top one place '+((i%2?1:-1)*n>0?'right.':'left.'),
 note:'Play the '+['first','second','third','fourth','fifth'][i]+' bell from the left.',
 orbit:'Turn the '+pos(i)+' sky one step '+dir+'.',
 beam:'Press the '+(n===1?'left':'right')+' side of the '+pos(i)+' wheel.'
 }[name]
 return {words:tip||list.at(-1),last:true,target,action}
}
