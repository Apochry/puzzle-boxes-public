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
 for(let [f,q,v] of [[133,.48,.34],[680,.81,.094],[5600,.49,.046]]){
  let src=ac.createBufferSource(),b=ac.createBiquadFilter(),g=ac.createGain();src.buffer=noise;src.loop=true;b.type='lowpass';b.frequency.value=f;b.Q.value=q;g.gain.value=v
  src.connect(b);b.connect(g);g.connect(wind);src.start()
  swell(g.gain,.061+Math.random()*.035,v*.5)
 }
 for(let f of [65.41,98,130.84,196,246.94,329.63]){
  let o=ac.createOscillator(),g=ac.createGain()
  o.frequency.value=f;g.gain.value=2.3/f;o.connect(g);g.connect(wind);o.start()
  swell(g.gain,.013+Math.random()*.029,2.23/f);swell(o.frequency,.11,.17)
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
 let f=[392,440,523.25,587.33,659.25][i]
 voice(f,.2*level,1.91,delay,.013);voice(f*2.008,.08*level,1.35,delay);voice(f*3.02,.04*level,.52,delay);voice(f*.5,.07*level,1.3,delay,.041)
 scrape(1860,.12,.066,delay)
}
export function fx(k='tick'){
 let d=Math.random()*.13+.93
 switch(k){
 case 'tick':scrape(2500*d,.25,.077);voice(1150*d,.067,.105,0,.001,'sine',.68);voice(237*d,.17,.091);break
 case 'snap':scrape(1760,.4,.097);voice(390*d,.22,.165,0,.004,'triangle',.55);voice(1374,.046,.265,.014);break
 case 'move':scrape(520,.29,.762);for(let i=0;i<5;i++){scrape(1340,.096,.12,.055*i);voice(193*d,.065,.117,.055*i)}break
 case 'glass':voice(1140,.087,1.1);voice(1841,.05,1.64,.032);scrape(675,.36,.138);break
 case 'paper':scrape(960,.158,.57);scrape(2360,.088,.38,.125);break
 case 'unlock':for(let i=0;i<8;i++){voice(165+i*10,.12,.13,i*.059,.004,'triangle',.7);scrape(1250,.163,.116,i*.059)}
 scrape(370,.63,1.36);voice(85,.317,.77,.46,.003,'sine',.42);bell(0,.41,.6);bell(3,.59,.53);break
 case 'fail':voice(165,.141,.53,0,.005,'triangle',.88);voice(110,.16,.7,.115);scrape(380,.36,.35);break
 case 'raise':scrape(210,.8,2.72);for(let i=0;i<22;i++)scrape(870+400*Math.sin(i*.28),.2,.235,i*.075);voice(97,.15,2.6,0,.26,'triangle',1.3);voice(58,.42,1,1.69);break
 case 'final':for(let j=0;j<2;j++)[130.81,196,261.63,329.63,392,523.25,587.33,783.99].forEach((f,i)=>voice(f*(1+.0017*j),.112,11-i*.23,i*.31,.79));scrape(230,.87,5);break
 }
}

// A sparse bowed-glass score. Leave the foreground to the mechanisms.
let lastPhrase=0,verse=0,wetGain
const harmony=[[130.81,196,293.665,392],[123.47,185,246.94,369.99],[110,164.814,220,329.63],[87.31,130.81,196,261.63]]
export function shore(muted=false,day=false){
 if(!ac||ac.state!=='running'||muted)return
 let t=ac.currentTime
 if(t<lastPhrase)return
 lastPhrase=t+13+Math.random()*7
 const notes=(day?[110,164.81,277.18,329.63]:harmony[verse%4])
 verse++
 for(let j=0;j<4;j++){
  let f=notes[j],delay=Math.random()*3+j*.74
  for(let k=0;k<2;k++){
   let g=ac.createGain(),o=ac.createOscillator(),p=ac.createStereoPanner(),b=t+delay
   o.frequency.value=f*(1+.0017*k)
   g.gain.setValueAtTime(.00001,b);g.gain.linearRampToValueAtTime(.02/(1+j*.36),b+3.85);g.gain.exponentialRampToValueAtTime(.00001,b+15)
   p.pan.value=k?.64:-.64;o.connect(g);g.connect(p);p.connect(wind);o.start(b);o.stop(b+16)
  }
 }
 for(let j=0;j<6;j++){let f=notes[(verse+j*3)%4],t=2+j*1.52;voice(f*2,.012,3.91,t,.021);voice(f*4.004,.004,1.4,t,.006);scrape(3100,.026,.086,t+.04)}
 if(verse%3===2&& !day){
  let b=ac.createBiquadFilter(),src=ac.createBufferSource(),g=ac.createGain()
  b.type='lowpass';b.frequency.value=107;b.Q.value=3.2
  src.buffer=noise;src.connect(b);b.connect(g);g.connect(wind)
  g.gain.setValueAtTime(.00001,t);g.gain.exponentialRampToValueAtTime(.78,t+.9);g.gain.linearRampToValueAtTime(.39,t+2.51);g.gain.exponentialRampToValueAtTime(.0001,t+5.7)
  src.start(t);src.stop(t+5.9)
 }
}
export function audioVisibility(hidden){
 if(!ac)return
 if(hidden)ac.suspend().catch(()=>{})
 else ac.resume().catch(()=>{})
}

