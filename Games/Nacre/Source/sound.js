let ac,main,echo,wind,noise,volume=.66,ambience=.45
export function levels(a,b){
 volume=a;ambience=b
 if(ac){main.gain.setTargetAtTime(a,ac.currentTime,.035);wind.gain.setTargetAtTime(b,ac.currentTime,.07)}
}
export function audio(){
 if(ac){if(ac.state==='suspended')ac.resume();return}
 try{
 ac=new AudioContext()
 main=ac.createGain();main.gain.value=volume
 const limit=ac.createDynamicsCompressor();main.connect(limit);limit.connect(ac.destination)
 wind=ac.createGain();wind.gain.value=ambience;wind.connect(main)
 echo=ac.createConvolver()
 const ir=ac.createBuffer(2,ac.sampleRate*2,ac.sampleRate)
 noise=ac.createBuffer(2,ac.sampleRate*6,ac.sampleRate)
 for(let j=0;j<2;j++){
  let a=ir.getChannelData(j),b=noise.getChannelData(j)
  for(let i=0;i<a.length;i++)a[i]=(Math.random()*2-1)*Math.pow(1-i/a.length,4.5)
  for(let i=0;i<b.length;i++)b[i]=Math.random()*2-1
 }
 echo.buffer=ir
 let wet=ac.createGain();wet.gain.value=.29;echo.connect(wet);wet.connect(main)
 function swell(target,rate,scale){
  let lfo=ac.createOscillator(),g=ac.createGain();lfo.frequency.value=rate;g.gain.value=scale;lfo.connect(g);g.connect(target);lfo.start()
 }
 for(let [f,q,v] of [[166,.74,.387],[882,.83,.094],[5550,.44,.049]]){
  let src=ac.createBufferSource(),b=ac.createBiquadFilter(),g=ac.createGain();src.buffer=noise;src.loop=true;b.type='lowpass';b.frequency.value=f;b.Q.value=q;g.gain.value=v
  src.connect(b);b.connect(g);g.connect(wind);src.start()
  swell(g.gain,.061+Math.random()*.035,v*.5)
 }
 for(let f of [73.416,110,146.83,220,293.66,369.99]){
  let o=ac.createOscillator(),g=ac.createGain()
  o.frequency.value=f;g.gain.value=1.88/f;o.connect(g);g.connect(wind);o.start()
  swell(g.gain,.013+Math.random()*.029,1.86/f);swell(o.frequency,.11,.17)
 }
 }catch{ac=null}
}
function voice(f,gain,len,delay=0,attack=.004,type='sine',slide=1){
 if(!ac)return
 let t=ac.currentTime+delay,o=ac.createOscillator(),g=ac.createGain()
 o.type=type;o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(f*slide,t+len*.55)
 g.gain.setValueAtTime(.00001,t);g.gain.exponentialRampToValueAtTime(gain,t+attack);g.gain.exponentialRampToValueAtTime(.00001,t+len)
 o.connect(g);g.connect(main);g.connect(echo);o.start(t);o.stop(t+len+.05)
}
function scrape(freq,gain,len,delay=0,q=1.4){
 if(!ac)return
 let t=ac.currentTime+delay,o=ac.createBufferSource(),g=ac.createGain(),b=ac.createBiquadFilter()
 o.buffer=noise;b.type='bandpass';b.frequency.value=freq;b.Q.value=q
 g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(gain,t+Math.min(.08,len*.1));g.gain.exponentialRampToValueAtTime(.00001,t+len)
 o.connect(b);b.connect(g);g.connect(main);g.connect(echo);o.start(t,Math.random()*2);o.stop(t+len+.05)
}
export function bell(i,delay=0,level=1){
 let f=[369.99,440,493.88,587.33,659.25][i]
 voice(f,.2*level,1.91,delay,.013);voice(f*2.008,.08*level,1.35,delay);voice(f*3.02,.04*level,.52,delay);voice(f*.5,.07*level,1.3,delay,.041)
 scrape(1860,.12,.066,delay)
}
export function fx(k='tick'){
 let d=Math.random()*.13+.93
 switch(k){
 case 'tooth':voice(571*d,.056,.078,0,.002,'triangle',.81);scrape(2132*d,.149,.067,.008);voice(1810*d,.017,.053,.017);break
 case 'tick':scrape(2500*d,.25,.077);voice(1150*d,.067,.105,0,.001,'sine',.68);voice(237*d,.17,.091);break
 case 'snap':scrape(1760,.4,.097);voice(390*d,.22,.165,0,.004,'triangle',.55);voice(1374,.046,.265,.014);break
 case 'move':scrape(520,.29,.762);for(let i=0;i<5;i++){scrape(1340,.096,.12,.055*i);voice(193*d,.065,.117,.055*i)}break
 case 'glass':voice(1140,.087,1.1);voice(1841,.05,1.64,.032);scrape(675,.36,.138);break
 case 'wave':scrape(411,.32,.684);scrape(2460,.084,.488,.168,.664);voice(279,.093,.309,0,.006,'sine',.521);break
 case 'ratchet':scrape(781,.44,.842,.01);for(let j=0;j<7;j++){let t=.092*j;voice(174+d*126,.099,.116,t,.006,'triangle',.548);voice(1128,.044,.063,t+.019);scrape(2130,.148,.061,t+.023)}break
 case 'unlock':for(let i=0;i<8;i++){voice(165+i*10,.12,.13,i*.059,.004,'triangle',.7);scrape(1250,.163,.116,i*.059)}
 scrape(370,.63,1.36);voice(85,.317,.77,.46,.003,'sine',.42);bell(0,.41,.6);bell(3,.59,.53);break
 case 'fail':voice(165,.141,.53,0,.005,'triangle',.88);voice(110,.16,.7,.115);scrape(380,.36,.35);break
 case 'raise':scrape(210,.8,2.72);for(let i=0;i<22;i++)scrape(870+400*Math.sin(i*.28),.2,.235,i*.075);voice(97,.15,2.6,0,.26,'triangle',1.3);voice(58,.42,1,1.69);break
 case 'final':sing();for(let j=0;j<2;j++)[110,146.83,220,293.66,440,554.37,659.25,880].forEach((f,i)=>voice(f*(1+.0017*j),.112,11-i*.23,i*.31,.79));scrape(230,.87,5);break
 }
}

// A plucked string with a bent attack, a slow after-ring and a separate body resonance.
function string(f,time,v=1){
 if(!ac)return
 for(let j=1;j<=6;j++){
  let t=ac.currentTime+time,g=ac.createGain(),o=ac.createOscillator()
  let note=f*j*(1+.00016*j*j)
  o.frequency.setValueAtTime(note*1.013,t)
  o.frequency.exponentialRampToValueAtTime(note,t+.063)
  o.frequency.exponentialRampToValueAtTime(note*.996,t+1.4)
  g.gain.setValueAtTime(.00001,t)
  g.gain.linearRampToValueAtTime(.084*v/j,t+.006)
  g.gain.exponentialRampToValueAtTime(.00001,t+3.46/Math.sqrt(j))
  o.connect(g);g.connect(wind);o.start(t);o.stop(t+3.57)
 }
}
// Two overtoned voices with independent pitch curves
export function sing(delay=0){
 if(!ac)return
 for(let i=0;i<2;i++)for(let j=1;j<5;j++){
  let t=ac.currentTime+delay+1.12+2.79*i,o=ac.createOscillator(),g=ac.createGain(),p=ac.createStereoPanner()
  p.pan.value=i===0?-.254:.3
  let notes=i===0?[82,171,189,162,121,98]:[288,348,401,390,302,241]
  let duration=i===0?4.38:2.71
  o.frequency.setValueAtTime(notes[0]*j,t)
  notes.slice(1).forEach((f,k)=>o.frequency.exponentialRampToValueAtTime(f*j,t+duration*[.198,.336,.5,.677,1][k]))
  let vibrato=ac.createOscillator(),depth=ac.createGain()
  vibrato.frequency.value=4.23+i;depth.gain.value=j*(.97+i*1.9)
  vibrato.connect(depth);depth.connect(o.frequency);vibrato.start(t);vibrato.stop(t+duration)
  g.gain.setValueAtTime(.00001,t)
  g.gain.linearRampToValueAtTime((i?.078:.164)/(j*j),t+.61)
  g.gain.linearRampToValueAtTime((i?.041:.112)/(j*j),t+duration*.61)
  g.gain.exponentialRampToValueAtTime(.00001,t+duration)
  o.connect(g);g.connect(p);p.connect(main);p.connect(echo);o.start(t);o.stop(t+duration+.01)
 }
}
let nextPhrase=0,verse=0,nextSwell=0,nextCall=0
const phrases=[[0,2,3,6,5,2],[1,0,4,2,6,5],[3,4,7,5,2,1],[5,6,7,9,6,4]]
const octave=[146.83,164.81,185,220,246.94,293.66,329.63,369.99,440,493.88]
export function shore(muted=false,day=false){
 if(!ac||ac.state!=='running'||muted)return
 let t=ac.currentTime
 if(t>=nextSwell){
  nextSwell=t+6.2+3*Math.random()
  let dur=5.1+Math.random()
  for(let i=0;i<3;i++){
   let b=ac.createBiquadFilter(),src=ac.createBufferSource(),g=ac.createGain(),pan=ac.createStereoPanner()
   b.type='bandpass';b.Q.value=.84
   let centre=[141,701,2762][i]
   b.frequency.setValueAtTime(centre*.69,t)
   b.frequency.exponentialRampToValueAtTime(centre*1.116,t+1.91)
   b.frequency.exponentialRampToValueAtTime(centre*.499,t+dur)
   src.buffer=noise;src.loop=true;src.connect(b);b.connect(g);g.connect(pan);pan.connect(wind)
   pan.pan.setValueAtTime(-.51,t);pan.pan.linearRampToValueAtTime(.65,t+dur)
   g.gain.setValueAtTime(.00001,t)
   g.gain.linearRampToValueAtTime([.37,.159,.039][i],t+1.521+i*.28)
   g.gain.linearRampToValueAtTime([.16,.084,.011][i],t+3.59)
   g.gain.exponentialRampToValueAtTime(.00001,t+dur)
   src.start(t,Math.random()*2);src.stop(t+dur)
  }
 }
 if(day&&t>=nextCall){if(nextCall)sing();nextCall=t+34+Math.random()*9}
 if(t<nextPhrase)return
 nextPhrase=t+15.2+Math.random()*6.1
 let notes=phrases[verse++%phrases.length]
 for(let i=0;i<notes.length;i++){
  let delay=[.27,1.426,1.767,4.058,5.397,7.811][i]
  string(octave[notes[i]],delay,.711)
  if(i===2||i===5)string(octave[notes[i]]*.5,delay+.081,.442)
 }
}
export function audioVisibility(hidden){
 if(!ac)return
 if(hidden)ac.suspend().catch(()=>{})
 else ac.resume().catch(()=>{})
}

