import * as R from './logic.mjs'
import {plan,pathIce} from './solve.mjs'
const pages={
 clock:['The three hands of the year share one midnight.','Bring all three pointers to XII. Each ring can also carry a neighbour. Click to advance, or hold Alt while clicking to reverse.'],
 latch:['Two stars have thawed.','Look for a blue clasp above each mountain scene.'],
 fold:['A heart beats at the centre of the dial.','Push the ruby at the centre.'],
 snow:['Winter comes to both gardens at once.','Bring both stones to their snowflakes together. The lower table mirrors left and right. A wall can hold one stone while the other moves.'],
 suns:['The second season follows the first.','Reach both suns together. The red buttons return both stones to the snowflakes.'],
 left:['A handle has come loose under the setting sun.','Pull the brass handle low on the left face.'],
 right:['The other side of the cabinet is still cold.','Pull the handle low on the right face.'],
 forest:['Imagine standing at each numbered window and looking into the forest. A taller tree hides the shorter ones behind it.','Grow one tree of each height from 1 to 4 in every row and column. Each numeral counts visible trees along its arrow. Click a tree to add a tier.'],
 lake:['One wind, three skaters. The stars beneath the ice have different shapes.','Use the arrows or swipe. Every stone slides until blocked. Match the stars to their sockets. The red button resets the lake.'],
 brass:['A piece on the lowered leaf is loose now.','Lift the perforated gold disc. Study the music beneath it before you leave.'],
 silver:['Something is hidden beneath the frost.','Lift the silver grille from the lowered leaf. Remember the notes underneath.'],
 dock:['A grille needs light behind it. Look for a circular frame with the same diameter.','Fit the loose screens over the field of brass studs at the back.'],
 mask:['Turn the cabinet around. Two coloured skies should reveal just five stars.','Turn the sun and snow gears until the openings show each value from one to five exactly once.'],
 play:['The two rows of pearls run in the same direction.','Press the exposed buttons in order from one dot to five.'],
 locks:['The reading stand is still bolted to the roof.','Slide the pair of brass bolts at the top of the grilles.'],
 song:['The two scores on the side leaves are parts of a single melody. Look at the row of gems beneath the stag.','Read the gems from left to right. For each, play the next note from the matching coloured score. Count dots to choose a bell, lowest pitch first on the left.'],
 open:['Follow the lights beneath the stag.','Pull the illuminated band at the foot of the stag.'],
 rail:['An express must call at four stations, in order, before exiting at the opposite corner. Some points change behind it.','Turn the gold-rimmed tiles. Red double arrows flip after each pass, even on fixed tiles. Crossroads go straight. Visit I to IV in order, then exit right. Press the green arrow to run.'],
 split:['The line has split down the middle.','Slide each section away using the paired arrows at the edges.'],
 lace:['The ruby spool holds a single unbroken thread. Each numbered field counts the sides the thread must touch.','From the top left, join adjacent studs in one loop without revisiting a stud. A ring means zero. Retrace to undo, or press the red bar to clear.'],
 sewn:['The loom has become a drawer.','Pull the red bar at the foot of the green panel.'],
 herb:['The thread fences off a little plot. The flower seals each have a tiny map of the garden.','There are two records for each position. Press the seven flower seals inside your loop. An outside seal can be replaced by pressing its partner.'],
 garden:['Each flower belongs in the position shown on its seal. You can revisit the thread drawer to change the marks around the bases.','The three red keys rotate groups of three, sharing the centre. Match the top of each bud to the little symbols around its base.'],
 read:['Three small shutters have opened. Remember the hours.','Read the symbols and numerals, then turn the sun key at the bottom right. You can return to the garden to look again.'],
 return:['Winter has changed the gears. The three signs in the garden each have an hour.','Set each pointer to its matching hour from the garden. The inner ring now reverses the outer, and the outer moves two hours at a time.'],
 strike:['One last heartbeat.','Press the ruby in the centre of the clock.'],
 end:['The winter garden has flowered.','Use the pause menu to see the finale again.']
}
export function guide(s,f,l){
 let st=R.stage(s),target=R.focus(s)
 if(s.port===2&&s.plates.length<2&&!l){
  if(f==='east'&&s.wings[1]&&!R.landed(s))st='lake'
  if(f==='west'&&s.wings[0]&&!R.grown(s))st='forest'
 }
 let action=l===2?plan(s):null
 if(action?.k==='press'||st==='garden'&&!R.planted(s)){target='herb';st='herb'}
 if(!l&&s.lace&&!R.spring(s)&&f==='herb')st='herb'
 let words=pages[st][Math.min(l,1)]
 if(st==='lake'&&!pathIce(s))words='The stones are trapped. Use the red reset at the bottom right, or undo a move.'
 if(action)words=action.k==='sew'&&action.i===s.thread.at(-2)?'Retrace one stitch here.':action.k==='dial'?'Click this ring once clockwise.':'Try the marked part once.'
 return {words,target,action,last:l===2||st==='end'}
}
