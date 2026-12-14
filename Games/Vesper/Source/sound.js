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
 for(let [f,q,v] of [[102,.63,.262],[629,.813,.068],[4425,.44,.023]]){
  let src=ac.createBufferSource(),b=ac.createBiquadFilter(),g=ac.createGain();src.buffer=noise;src.loop=true;b.type='lowpass';b.frequency.value=f;b.Q.value=q;g.gain.value=v
  src.connect(b);b.connect(g);g.connect(wind);src.start()
  swell(g.gain,.061+Math.random()*.035,v*.5)
 }
 for(let f of [73.416,110,146.83,220,293.66,369.99]){
  let o=ac.createOscillator(),g=ac.createGain()
  o.frequency.value=f;g.gain.value=1.37/f;o.connect(g);g.connect(wind);o.start()
  swell(g.gain,.013+Math.random()*.029,1.29/f);swell(o.frequency,.11,.17)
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
 let f=[293.665,311.13,369.994,440,587.33][i]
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
 case 'wood':scrape(801*d,.149,.094);voice(250*d,.08,.109,.013,.002,'triangle',.68);scrape(1976,.12,.058,.113);break
 case 'roll':scrape(691*d,.123,.119);voice(437*d,.067,.067);voice(178*d,.163,.149,.202,.002,'sine',.753);voice(987*d,.068,.077,.216);scrape(1774*d,.15,.12,.201);break
 case 'silk':scrape(1624*d,.169,.17);voice(850*d,.065,.082,.051,.004,'triangle',1.27);voice(413*d,.051,.201,.075);break
 case 'slide':scrape(1381*d,.24,.265);scrape(415*d,.41,.309);voice(208*d,.103,.173,.197,.002,'triangle',.689);scrape(2919,.154,.051,.201);break
 case 'orbit':for(let j=0;j<4;j++){voice(312*d,.071,.111,.069*j,.002,'triangle',1.24);scrape(2287,.101,.083,.069*j)}
 voice(792,.019,.652,.29);voice(167,.14,.137,.291);break
 case 'cast':scrape(430,.16,.31);scrape(2220,.136,.13,.151);voice(391*d,.085,.161,.155,.002,'sine',1.02);break
 case 'city':scrape(261,.49,2.437);voice(93*d,.131,1.796,.047,.49,'triangle',1.51)
 for(let j=0;j<4;j++){scrape(1022+267*j,.157,.367,1.36+j*.283);voice(188,.15,.141,1.42+j*.281,.001,'triangle',.663);bell([0,1,2,3][j],1.67+j*.29,.393)}break
 case 'wave':scrape(411,.32,.684);scrape(2460,.084,.488,.168,.664);voice(279,.093,.309,0,.006,'sine',.521);break
 case 'ratchet':scrape(781,.44,.842,.01);for(let j=0;j<7;j++){let t=.092*j;voice(174+d*126,.099,.116,t,.006,'triangle',.548);voice(1128,.044,.063,t+.019);scrape(2130,.148,.061,t+.023)}break
 case 'unlock':for(let i=0;i<8;i++){voice(165+i*10,.12,.13,i*.059,.004,'triangle',.7);scrape(1250,.163,.116,i*.059)}
 scrape(370,.63,1.36);voice(85,.317,.77,.46,.003,'sine',.42);bell(0,.41,.6);bell(3,.59,.53);break
 case 'fail':voice(165,.141,.53,0,.005,'triangle',.88);voice(110,.16,.7,.115);scrape(380,.36,.35);break
 case 'tambour':
  scrape(362,.297,1.18,1.11)
  for(let j=1;j<=9;j++){
   let t=1.12+1.18*Math.acos(1-2*j/10)/Math.PI
   scrape(2238+59*j,.24,.069,t);voice(345+j*14,.046,.148,t,.003,'triangle',.677)
  }
  voice(124,.125,.391,2.237);break
 case 'raise':scrape(210,.8,2.72);for(let i=0;i<22;i++)scrape(870+400*Math.sin(i*.28),.2,.235,i*.075);voice(97,.15,2.6,0,.26,'triangle',1.3);voice(58,.42,1,1.69);break
 case 'final':sing();for(let j=0;j<2;j++)[73.42,146.83,220,293.66,369.99,440,587.33,880].forEach((f,i)=>voice(f*(1+.0017*j),.112,11-i*.23,i*.31,.79));scrape(230,.87,5);break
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
// The automaton whistles through two tiny pipes. A pair of notes replies from the terrace.
function trill(t,hz,d,pitch,volume,pan=0,distant=false){
 const src=ac.createOscillator(),a=ac.createGain(),st=ac.createStereoPanner()
 let now=ac.currentTime+t
 st.pan.value=pan
 const v=ac.createOscillator(),depth=ac.createGain()
 v.frequency.setValueAtTime(14.81,now);depth.gain.setValueAtTime(9.01,now);depth.gain.linearRampToValueAtTime(31,now+d)
 v.connect(depth);depth.connect(src.frequency);v.start(now);v.stop(now+d)
 src.frequency.setValueAtTime(hz*.838,now)
 src.frequency.exponentialRampToValueAtTime(hz,now+.039)
 src.frequency.exponentialRampToValueAtTime(hz*pitch,now+.877*d)
 src.frequency.exponentialRampToValueAtTime(hz*pitch*.926,now+d)
 a.gain.setValueAtTime(.00001,now);a.gain.exponentialRampToValueAtTime(volume,now+.037)
 a.gain.setTargetAtTime(.00001,now+.62*d,.099*d)
 src.connect(a);a.connect(st);st.connect(distant?wind:main)
 if(!distant)st.connect(echo)
 src.start(now);src.stop(now+d+.1)
}
export function sing(delay=0){
 if(!ac)return
 for(let [t,f,d,ratio] of [[.13,880,.466,1.285],[.568,1174.66,.189,1.084],[.804,1318.5,.584,.865],[1.853,739.99,.47,1.189],[2.362,1174.66,.936,1.486]]){
  trill(delay+t,f,d,ratio,.027,-.24)
  trill(delay+t+.598,f*.748,d,ratio,.017,.38)
 }
}
let nextPhrase=0,verse=0,nextCall=0,nextTick=0
const phrases=[
 [0,4,7,8,7,6,4,3,2,1,0],
 [7,6,4,5,4,3,2,1,2,1,0],
 [0,2,3,4,3,1,0,6,5,3,4],
 [2,3,4,7,8,9,8,7,6,4,7],
 [0,7,9,8,7,8,4,3,2,1,0]]
const octave=[146.83,155.56,184.997,196,220,233.08,261.63,293.66,311.13,369.99]
export function shore(muted=false,day=false){
 if(!ac||ac.state!=='running'||muted)return
 let t=ac.currentTime
 if(t>=nextTick){
  let src=ac.createBufferSource(),b=ac.createBiquadFilter(),g=ac.createGain()
  src.buffer=noise;b.type='bandpass';b.Q.value=6.48;b.frequency.value=nextTick%1<.5?2724:1821
  g.gain.setValueAtTime(.037,t);g.gain.exponentialRampToValueAtTime(.00001,t+.037)
  src.connect(b);b.connect(g);g.connect(wind);src.start(t,Math.random(),.046)
  nextTick=Math.floor(t*2)*.5+.5
 }
 if(t>=nextCall){
  if(nextCall){
   let p=Math.random()-.5
   trill(.13,1244.51,.518,1.18,.01,p,true);trill(.688,1571,.37,.86,.009,p,true)
  }
  nextCall=t+28+Math.random()*18
 }
 if(t<nextPhrase)return
 nextPhrase=t+17.67+Math.random()*8.11
 let notes=phrases[verse++%phrases.length]
 let delays=[.173,1.84,2.689,3.097,3.216,4.404,5.266,6.977,7.381,8.61,9.051]
 for(let i=0;i<notes.length;i++){
  let time=delays[i],hz=octave[notes[i]]
  string(hz,time,i===4?.211:.577)
  string(hz*1.00158,time+.019,.218)
  if(i===0||i===6||i===10)string(hz*.5,time+.013,.588)
  if(day||i===3)string(hz*2,time+.03,.201)
 }
}
export function audioVisibility(hidden){
 if(!ac)return
 if(hidden)ac.suspend().catch(()=>{})
 else ac.resume().catch(()=>{})
}

