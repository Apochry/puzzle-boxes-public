import * as T from 'three'
export {T}
export const $=s=>document.getElementById(s), TAU=Math.PI*2, clamp=(a,b,c)=>Math.max(b,Math.min(c,a)),mix=(a,b,t)=>a+(b-a)*t,mod=(x,n)=>((x%n)+n)%n
export const data={},P={},V=T.Vector3,scene=new T.Scene(),cam=new T.PerspectiveCamera(29,1,.35,168),root=new T.Group(),spin=new T.Group()
let renderer,screen,post,postCam,target,env,lights,background
const image=(key)=>new Promise((ok,err)=>{const im=new Image();im.onload=()=>ok(im);im.onerror=err;im.src=ASSETS[key]})
function workshop(){
 const W=512,H=256,pixels=new Float32Array(W*H*4)
 for(let j=0;j<H;j++)for(let i=0;i<W;i++){
  let a=TAU*(i/W-.5),b=Math.PI*(j/H-.5),x=Math.cos(a)*Math.cos(b),y=Math.sin(b),z=Math.sin(a)*Math.cos(b)
  let col=[.083,.072,.065]
  function light(c,n){for(let k=0;k<3;k++)col[k]+=c[k]*n}
  light([.23,.32,.41],Math.max(0,y))
  light([.19,.1,.058],Math.max(0,-y))
  light([1,.9,.8],2.7*Math.pow(Math.max(0,.85*y+.515*z),12))
  light([1,.57,.24],6.6*Math.pow(Math.max(0,-.81*x+.18*y+.55*z),13))
  light([.4,.74,1],4.6*Math.pow(Math.max(0,.88*x+.32*y-.35*z),8))
  if(z>.14&&x<-.48&&Math.abs(y-.29)<.52&&z<.59)light([1,.71,.42],19)
  if(z<.1&&x>.52&&Math.abs(y-.27)<.47&&Math.abs(Math.sin((z+.36)*17))>.17&&Math.abs(y-.11)>.027)light([.59,.66,1],13)
  if(y>.92&&z<0)light([1,.81,.66],5)
  if(Math.abs(y-.03)<.034&&z>.45)light([.91,.61,.31],2.35)
  pixels.set([...col,1],4*(i+j*W))
 }
 let e=new T.DataTexture(pixels,W,H,T.RGBAFormat,T.FloatType)
 e.mapping=T.EquirectangularReflectionMapping;e.needsUpdate=true
 return e
}
function texture(){
 const w=1024,v=document.createElement('canvas');v.width=v.height=w
 let c=v.getContext('2d'),im=c.createImageData(w,w),z=5487
 const random=()=>((z=z*16807%2147483647)/2147483647)
 let a=Float32Array.from({length:w*w},random)
 function f(x,y,n){
  let u=x*n/w,v=y*n/w,i=u|0,j=v|0,r=u-i,t=v-j,k=(i+1)%n,l=(j+1)%n
  return mix(mix(a[i+n*j],a[k+n*j],r),mix(a[i+n*l],a[k+n*l],r),t)
 }
 for(let y=0;y<w;y++)for(let x=0;x<w;x++){
  let p=x+w*y,j=4*p,n=f(x,y,8)*.32+f(x,y,16)*.2+f(x,y,32)*.17+f(x,y,64)*.12+f(x,y,128)*.09+f(x,y,256)*.06+a[p]*.04
  im.data[j]=clamp(128+540*(n-.5),0,255);im.data[j+1]=255*a[p];im.data[j+2]=122+90*(f(x,y,256)-.5);im.data[j+3]=255
 }
 c.putImageData(im,0,0)
 for(let i=0;i<3700;i++){
  let x=random()*w,y=random()*w,t=random()*6.28,d=2+random()**4*120
  c.strokeStyle=random()<.5?'rgba(40,25,0,.43)':'rgba(231,184,255,.56)';c.lineWidth=.25+random()*.88;c.beginPath();c.moveTo(x,y);c.lineTo(x+d*Math.sin(t),y+d*Math.cos(t));c.stroke()
 }
 let map=new T.CanvasTexture(v);map.wrapS=map.wrapT=T.RepeatWrapping;map.anisotropy=4;return map
}
// Attenuate compartments behind the movable cheeks and shutters.
export const lens=new T.Vector3(.5,.5,0)
const aperture=new T.Vector4(),roof=new T.Vector3(),pixelSize=new T.Vector2()
function finish([col,metalness,roughness],k,noise){
 let m=new T.MeshStandardMaterial({color:'#'+col,metalness,roughness})
 m.name=k
 if(k==='crystal'){m.transparent=true;m.opacity=.462;m.depthWrite=false;m.envMapIntensity=1.6}
 if(['lamp','aqua','milk','coral','topaz','flame','sunray0','sunray1'].includes(k)){m.emissive.copy(m.color);m.emissiveIntensity=k=='topaz'?1.08:k=='flame'?1.77:k.startsWith('sunray')?3.1:1.5}
 let kind=k=='crystal'?6:k=='wood'?1:k=='leather'?2:metalness>.6?3:['nacre','shell','mica','pearl'].includes(k)?5:['viridian','neel','malachite','lapis','mint','ultra','enamel','glass'].includes(k)?4:0
 m.onBeforeCompile=s=>{
  s.uniforms.grain={value:noise};s.uniforms.loupe={value:lens};s.uniforms.pixelSize={value:pixelSize};s.uniforms.aperture={value:aperture};s.uniforms.roof={value:roof}
  s.vertexShader='uniform vec4 aperture; uniform vec3 roof; varying float enclosure; varying vec3 pnt; varying vec3 nor;\n'+s.vertexShader.replace('#include <begin_vertex>',`
    #include <begin_vertex>
    pnt=position;nor=normal;
    vec3 wp=(modelMatrix*vec4(position,1.)).xyz;
    vec2 pl=vec2(dot(roof.xy,wp.xz),dot(vec2(roof.y,-roof.x),wp.xz));
    enclosure=1.-.42*(1.-smoothstep(3.84,4.22,abs(pl.x)))*(1.-smoothstep(2.34,2.76,abs(pl.y)))*smoothstep(.6,1.,wp.y)*(1.-smoothstep(3.1,4.34,wp.y));
  `)
  s.fragmentShader='uniform vec3 loupe; uniform vec2 pixelSize; varying float enclosure; uniform sampler2D grain; varying vec3 pnt; varying vec3 nor;\n#define KIND '+kind+'\n'+s.fragmentShader.replace('#include <roughnessmap_fragment>',`
   #include <roughnessmap_fragment>
   ${k==='azoth'?'if(loupe.z<=0. || length((gl_FragCoord.xy/pixelSize-loupe.xy)*pixelSize)>loupe.z*pixelSize.y)discard;':''}
   vec3 an=abs(nor);
   vec2 tc=(an.z>.7?pnt.xy:an.x>an.y?pnt.yz:pnt.xz);
   tc+=vec2(pnt.z+pnt.x,pnt.y)*.031;
   vec3 tarnish=texture2D(grain,tc*.365).rgb;
   vec3 fleck=texture2D(grain,tc*1.85).rgb;
   float oxide=tarnish.r*.72+fleck.r*.28;
   float grit=tarnish.g-.50;
   float scratch=tarnish.b-.48;
   #if KIND == 1
   vec2 uv=tc*vec2(.16,1.48);
   uv.y+=.119*texture2D(grain,uv*.167).r+.016*tarnish.r;
   vec3 w=texture2D(grain,uv).rgb;
   float grainline=sin(uv.y*84.+w.r*6.+w.b*1.6);
   diffuseColor.rgb*=vec3(1.03,.87,.77)*(.27+.24*grainline+.47*w.r+oxide*.48+grit*.25);
   roughnessFactor+=.16*(w.r-.5);
   #elif KIND == 3
   float wear=smoothstep(.52,.92,oxide);
   diffuseColor.rgb*=.61+.45*oxide+.31*grit+scratch*.78;
   diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.018,.06,.051),wear*.87);
   roughnessFactor+=grit*.11+scratch*.42+(oxide-.5)*.28;
   #elif KIND == 6
   float c=abs(dot(normalize(vViewPosition),normalize(vNormal)));
   diffuseColor.a=.34+.61*(1.-c*c);
   diffuseColor.rgb=mix(vec3(.006,.071,.122),diffuseColor.rgb,.315+.41*(1.-c));
   #elif KIND == 5
   float eye=abs(dot(normalize(vViewPosition),normalize(vNormal)));
   float tide=tc.x*.96+tc.y*1.42+tarnish.r*.58+.084*sin(tc.y*36.1+tc.x*9.51);
   vec3 sheen=.5+.5*cos(vec3(.65,2.741,5.089)+eye*9.93+tide*6.28);
   diffuseColor.rgb*=.76+.34*oxide+.107*grit+.044*sin(tide*74.);
   diffuseColor.rgb+=sheen*sheen*(.095+.272*(1.-eye));
   roughnessFactor+=scratch*.219+.081*(oxide-.5);
   #elif KIND == 4
   float frost=pow(max(0.,1.-abs(dot(normalize(vViewPosition),normalize(vNormal)))),2.4);
   float ribbon=sin(oxide*17.+tc.x*4.+sin(tc.y*16.+oxide*5.));
   diffuseColor.rgb*=.79+.28*oxide+.14*grit+.067*ribbon;
   diffuseColor.rgb+=vec3(.047,.152,.139)*frost*(1.+ribbon*.26);
   roughnessFactor+=scratch*.29+.14*(oxide-.5);
   #elif KIND == 2
   diffuseColor.rgb*=.55+.44*oxide+.58*tarnish.g;
   #else
   diffuseColor.rgb*=.79+oxide*.39+grit*.19+scratch*.36;
   roughnessFactor+=(oxide-.5)*.13+scratch*.22;
   #endif
  `).replace('#include <normal_fragment_maps>',`
    #include <normal_fragment_maps>
    normal=normalize(normal+vec3(grit,scratch*2.0,tarnish.r-.5)*.058);
  `).replace('#include <opaque_fragment>','outgoingLight*=enclosure;\n#include <opaque_fragment>')
 }
 m.customProgramCacheKey=()=>String(kind)+(k==='azoth'?'UV':'')
 return m
}
export function canvas(w,h,draw){
 const e=document.createElement('canvas');e.width=w;e.height=h;draw(e.getContext('2d'),w,h)
 let map=new T.CanvasTexture(e);map.colorSpace=T.SRGBColorSpace;map.anisotropy=8
 return map
}
export function lettering(parent,txt,x,y,z,h,col='#201307',a=0){
 let map=canvas(512,192,(c,w,t)=>{c.font='bold 132px Georgia';c.fillStyle=col;c.textBaseline='middle';c.textAlign='center';c.fillText(txt,w/2,t*.55,w-8)})
 let m=new T.Mesh(new T.PlaneGeometry(h*512/192,h),new T.MeshBasicMaterial({map,transparent:true,depthWrite:false,alphaTest:.1}))
 parent.add(m);m.position.set(x,y,z);m.rotation.z=a;return m
}
export function lightPart(name,col,power,filter){
 P[name].traverse(o=>{if(o.isMesh&&o.material.emissive&&(!filter||filter.includes(o.material.name))){
  if(!o.userData.solo){const base=o.material;o.material=base.clone();o.material.onBeforeCompile=base.onBeforeCompile;o.material.customProgramCacheKey=base.customProgramCacheKey;o.userData.solo=true}
  o.material.emissive.setHex(col);o.material.emissiveIntensity=power
 }})
}
async function model(){
 let binary=ASSETS.modelURL?await (async()=>{
  let r=await fetch(ASSETS.modelURL)
  if(!r.ok)throw Error('Could not load the cabinet')
  return await r.arrayBuffer()
 })():Uint8Array.from(atob(ASSETS.case),x=>x.charCodeAt(0))
 let buf=await new Response(new Blob([binary]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer()
 let end=new DataView(buf).getUint32(0,true)+4
 let md=JSON.parse(new TextDecoder().decode(new Uint8Array(buf,4,end-4)))
 let materials={},noise=texture()
 for(let [k,d] of Object.entries(md.palette))materials[k]=finish(d,k,noise)
 for(let [name,parent,p,r] of md.parts){
  let o=P[name]=new T.Group();o.name=name;o.position.set(...p);o.rotation.set(...r,'ZYX');(P[parent]||root).add(o)
 }
 for(let [part,k,n,l] of md.meshes){
  let g=new T.BufferGeometry(),v=new Int32Array(buf,end,4*n),sn=new Int8Array(buf,end,16*n),p=new Float32Array(3*n),norm=new Float32Array(3*n)
  for(let i=0;i<n;i++)for(let j=0;j<3;j++){p[i*3+j]=v[i*4+j]*.0001;norm[i*3+j]=sn[i*16+12+j]/126}
  end+=16*n
  g.setAttribute('position',new T.BufferAttribute(p,3));g.setAttribute('normal',new T.BufferAttribute(norm,3))
  g.setIndex(new T.BufferAttribute(new Uint32Array(buf,end,l),1));end+=4*l
  let o=new T.Mesh(g,materials[k]);o.receiveShadow=true;o.castShadow=part!='table'&&k!='azoth'&&k!=='crystal';P[part].add(o)
 }
 for(let [key,source] of md.copies){
  for(let child of P[source].children)if(child.isMesh)P[key].add(new T.Mesh(child.geometry,child.material))
  for(let child of P[key].children)if(child.isMesh)child.receiveShadow=child.castShadow=true
 }
 // table remains fixed as the instrument turns
 scene.add(cam);scene.add(spin);spin.add(root);root.rotation.x=-Math.PI/2
 let ground=new T.Group();ground.rotation.x=-Math.PI/2;ground.add(P.table);scene.add(ground)
 // Contact shadow under the cabinet
 let c=canvas(512,512,(ctx)=>{ctx.shadowColor='black';ctx.shadowBlur=47;ctx.fillStyle='black';ctx.shadowOffsetX=600;ctx.beginPath();ctx.roundRect(-530,106,372,302,55);ctx.fill()})
 let sh=new T.Mesh(new T.PlaneGeometry(14.73,9.95),new T.MeshBasicMaterial({map:c,transparent:true,opacity:.71,depthWrite:false}))
 sh.position.z=.013;root.add(sh);P.shade=sh;P.ground=ground
}
function studio(){
 scene.environment=workshop();scene.environmentIntensity=.435
 let key=new T.DirectionalLight(0xffdeb8,2.22);key.position.set(-8,14,9)
 key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.normalBias=.012;key.shadow.bias=-.00021
 Object.assign(key.shadow.camera,{left:-11.5,right:11.5,top:13,bottom:-10,near:.1,far:32})
 scene.add(key)
 let moon=new T.DirectionalLight(0x97dcff,2.69);moon.position.set(6,6,-4);scene.add(moon)
 let fill=new T.PointLight(0xffbc78,14,21);fill.position.set(-4,4,6);scene.add(fill)
 let sky=new T.HemisphereLight(0xffe9c1,0x97bccf,.23);scene.add(sky)
 // amber spill reflected from the hammered halo
 let lantern=new T.PointLight(0xffac58,1.01,4.26,2)
 P.lid.add(lantern);lantern.position.set(-1.26,-1.4,2.5)
 let sunrise=new T.DirectionalLight(0xffae63,0)
 sunrise.position.set(-8,3,-7);scene.add(sunrise)
 lights={key,moon,fill,sky,lantern,sunrise}
}
const shader=`
uniform sampler2D mv,dep,bg,dawn;
uniform float examining,aspect,tilt,motion,timer,finished,exposure,aa,cover;
uniform vec3 loupe;
varying vec2 glassUV;
vec2 v;
float dist(vec2 u){
 float d=texture2D(dep,u).x;
 return .35*168./(168.-d*167.65);
}
vec3 viewPoint(vec2 uv,float z){
 return vec3((uv-.5)*vec2(aspect,1.)*.51723*cover,-1.)*z;
}
float hash(vec2 x){return fract(52.982*fract(dot(x,vec2(.06711,.005837))));}
float occlusion(float z,vec3 p,vec3 n,float rand){
 vec2 dir=vec2(cos(6.283*rand),sin(6.283*rand));
 float f=0.;
 for(int j=0;j<14;j++){
  dir=mat2(-.737,.676,-.676,-.737)*dir;
  vec2 w=v+dir*vec2(1./aspect,1.)*(.008+float(j)*.023+rand*.023)/z;
  vec3 a=viewPoint(w,dist(w))-p;
  float d=length(a);
  f+=max(dot(n,a)/max(.0001,d)-.096,0.)*(1.-smoothstep(.02,.37,d));
 }
 return clamp(1.-f*.134,.27,1.);
}
void main(){
 // Refraction returns to unit scale at the bezel to keep the field continuous.
 vec2 delta=glassUV-loupe.xy;
 float rho=length(delta*vec2(aspect,1.))/max(.00001,loupe.z);
 float lensWeight=loupe.z>0.?1.-smoothstep(.19,1.,rho):0.;
 v=glassUV-delta*(.263*lensWeight);
 vec2 u=(v-.5)*vec2(min(1.,aspect/1.778),min(1.,1.778/aspect))*.99+.5+vec2(.004*sin(motion),-.019*tilt);
 vec3 room=textureLod(bg,u,1.04).rgb*1.11;
 room=mix(room,textureLod(dawn,u,1.08).rgb*1.14,finished);
 float rd=hash(gl_FragCoord.xy);
 vec4 obj=texture2D(mv,v);
 float z=dist(v);vec3 p=viewPoint(v,z);
 vec3 dn=normalize(cross(dFdx(p),dFdy(p)));
 if(z<165. && aa>.5) obj.rgb*=occlusion(z,p,dn,rd);
 // Warm pierced lanterns and suspended motes in the observatory.
 float sec=timer*.001;
 if(obj.a<.999){
  float flame=sin(sec*3.72)+.39*sin(sec*7.9)+.68*sin(sec*5.48+.94);
  float dd=length((u-vec2(.046,.671))*vec2(1.73,1.));
  room+=vec3(1.,.271,.061)*(.018+.0074*flame)*exp(-dd*14.);
  for(int i=0;i<2;i++){
   vec2 p=u*vec2(19.,10.7)*float(1+i);
   p+=vec2(.111*sin(.37*sec+u.y*6.87)+sec*.053,.56*sec);
   vec2 id=floor(p);
   float j=hash(id+float(i)*.81);
   vec2 d=fract(p)-.5+vec2(.239*sin(j*6.+sec*.301),.208*cos(j*38.+sec*.19));
   float mote=exp(-dot(d,d)*1271.)*pow(j,5.)*pow(.5+.5*sin(sec*.831+21.*j),2.);
   room+=mix(vec3(.8,.93,1.),vec3(.67,.84,1.),u.x)*mote*.76;
  }
 }
 if(examining>.5){
  vec2 local=(v-.5)*vec2(aspect,1.);
  float radius=length(local);
  vec3 velvet=mix(vec3(.002,.005,.014),vec3(.019,.061,.086),exp(-8.*radius*radius));
  velvet*=.916+.168*rd;
  room=velvet+.061*textureLod(bg,u,6.).rgb;
 }
 vec3 col=room*(1.-obj.a)+obj.rgb;
 float beam=.054*smoothstep(.45,1.,v.y)*smoothstep(.05,.8,v.x)*(1.-smoothstep(.02,1.,obj.a));
 col+=beam*vec3(.82,.37,.146)*(.7+.3*sin(v.x*74.-v.y*52.));
 vec3 glow=vec3(0.);
 for(int i=2;i<7;i++){
  vec3 b=textureLod(mv,v,float(i)).rgb;
  glow+=max(vec3(0),b-.58)*.099;
 }
 col=col+glow;
 if(loupe.z>0. && rho<1.){
  float edge=pow(rho,4.);
  col*=vec3(1.,1.075,1.068)*(1.-edge*.21);
  vec2 ng=delta*vec2(aspect,1.)/loupe.z;
  float line=exp(-1200.*pow(abs(length(ng+vec2(.108,-.159))-.698),2.));
  col+=vec3(.073,.143,.196)*line*smoothstep(.24,.61,ng.y-ng.x);
  col+=vec3(.031,.12,.122)*edge;
 }
 col*=exposure;
 float vign=length((v-.5)*vec2(1.06,1.17));
 col*=1.-.93*smoothstep(.26,.80,vign);
 vec2 sun=(u-vec2(.168,.283))*vec2(1.778,1.);
 float ray=atan(sun.x,sun.y);
 float solar=exp(-length(sun)*5.1)*(.89+.08*cos(ray*39.+.29*sec)+.083*sin(ray*53.-.23*sec));
 col+=finished*vec3(.859,.397,.12)*solar*(1.-.86*obj.a);
 col=mix(col,col*vec3(1.04,1.025,.997)+vec3(.014,.005,.012),finished);
 col=max(col,vec3(0));
 col=col*(2.51*col+.03)/(col*(2.43*col+.59)+.14);
 col=pow(max(col,vec3(.0)),vec3(.45454));
 col+=.012*(rd-.5);
 col+=vec3(.006,.011,.017);
 gl_FragColor=vec4(col,1.);
}`
export const opts={exposure:.621,quality:1}
export async function init(){
 renderer=new T.WebGLRenderer({canvas:$('world'),antialias:false,alpha:false,powerPreference:'high-performance'})
 renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap
 renderer.setClearColor(0x000000,0)
 renderer.shadowMap.autoUpdate=false
 let [room,sun]=await Promise.all([image('room'),image('room')])
 let dawn=new T.Texture(sun);dawn.colorSpace=T.SRGBColorSpace;dawn.needsUpdate=true
 background=new T.Texture(room);background.colorSpace=T.SRGBColorSpace;background.needsUpdate=true
 await model();studio()
 screen=new T.Scene();postCam=new T.OrthographicCamera(-1,1,1,-1,0,1)
 post=new T.ShaderMaterial({vertexShader:'varying vec2 glassUV; void main(){glassUV=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:shader,depthTest:false,depthWrite:false,
 uniforms:Object.fromEntries(Object.entries({mv:null,dep:null,bg:background,dawn,examining:0,loupe:lens,aspect:1,timer:0,tilt:0,motion:0,finished:0,exposure:1,aa:1,cover:1}).map(([k,value])=>[k,{value}]))})
 screen.add(new T.Mesh(new T.PlaneGeometry(2,2),post))
 resize()
}
export function resize(){
 let w=innerWidth,h=innerHeight,s=Math.min(opts.quality===2?Math.max(1.65,devicePixelRatio):opts.quality?Math.max(1.215,devicePixelRatio):devicePixelRatio,Math.sqrt((opts.quality==2?4500000:opts.quality?2470000:1050000)/(w*h)))
 renderer.setSize(Math.round(w*s),Math.round(h*s),false);renderer.getDrawingBufferSize(pixelSize)
 cam.aspect=w/h;cam.updateProjectionMatrix()
 lights.key.shadow.mapSize.setScalar([1024,2048,3072][opts.quality]);if(lights.key.shadow.map){lights.key.shadow.map.dispose();lights.key.shadow.map=null}if(target)target.dispose()
 target=new T.WebGLRenderTarget(Math.round(w*s),Math.round(h*s),{type:renderer.extensions.has('EXT_color_buffer_float')?T.HalfFloatType:T.UnsignedByteType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter,samples:opts.quality?4:0,depthTexture:new T.DepthTexture(Math.round(w*s),Math.round(h*s))})
 post.uniforms.mv.value=target.texture;post.uniforms.dep.value=target.depthTexture;post.uniforms.aspect.value=w/h
 post.uniforms.aa.value=opts.quality?1:0
 renderer.shadowMap.needsUpdate=true
}
export function air(time){
 if(DEBUG&&window.skip)return
 post.uniforms.timer.value=time
 renderer.setRenderTarget(null)
 renderer.render(screen,postCam)
}
// A faint reflection on the metal of the piece beneath the mouse, leaving its enamel unchanged.
const polished=new WeakMap()
let hover=''
export function pointerLight(name=''){
 if(name===hover)return false
 hover=name
 return true
}
function brighten(){
 const items=[]
 if(!hover||!P[hover])return items
 P[hover].traverseVisible(o=>{
  if(!o.isMesh||o.material.metalness<.58)return
  let base=o.material
  if(!polished.has(base)){
   let m=base.clone()
   m.onBeforeCompile=base.onBeforeCompile;m.customProgramCacheKey=base.customProgramCacheKey
   m.roughness*=.81
   m.color.multiplyScalar(1.16)
   m.emissive.setHex(0xffbf74);m.emissiveIntensity=.105
   polished.set(base,m)
  }
  if(base.emissiveIntensity>0&&base.emissive.getHex()!==0)return
  items.push([o,base]);o.material=polished.get(base)
 })
 return items
}
function held(view,wide){
 for(let i=0;i<2;i++){
  let o=P['plate'+i],h=o.userData.hand
  if(!h)continue
  if(!o.userData.floating){
   cam.add(o);o.traverse(m=>{if(m.isMesh)m.castShadow=false});o.userData.floating=true
  }
  cam.updateMatrixWorld()
  let {parent,z,a}=o.userData.seat
  let pos=cam.worldToLocal(parent.localToWorld(new T.Vector3(0,0,z)))
  let rot=cam.quaternion.clone().invert().multiply(parent.getWorldQuaternion(new T.Quaternion()))
  let dir=2*i-1,d=3.231,height=.51723*wide*d,ratio=cam.aspect,rad=Math.min(.098,.112*ratio)
  let x=dir*(ratio*.5-rad-Math.min(.187*ratio,Math.max(72/innerHeight,.068*ratio))),y=-.49+rad*(view.pocket??0)
  o.position.copy(pos).lerp(new T.Vector3(x*height,y*height,-d),h)
  o.position.z+=Math.sin(h*Math.PI)*1.83
  o.quaternion.copy(rot).slerp(new T.Quaternion().setFromEuler(new T.Euler(-.09,dir*.174,dir*.15)),h)
  o.scale.setScalar(mix(1,rad*height/1.634,h))
 }
}
export function render(view,time,dirty){
 let {a,h,y,z,size,shift=0,ending=0}=view
 let wide=clamp(view.wide||1,size/32,size/4.32)
 let d=size/(.51723*wide)
 let fov=T.MathUtils.radToDeg(2*Math.atan(.258615*wide))
 if(cam.fov!==fov){cam.fov=fov;cam.updateProjectionMatrix()}
 spin.rotation.y=-a
 aperture.set(0,0,0,0)
 roof.set(Math.cos(a),Math.sin(a),0)
 cam.position.set(view.x||0,y+d*Math.sin(h),z+d*Math.cos(h))
 cam.rotation.set(-h,0,0)
 cam.projectionMatrix.elements[8]=-shift;cam.projectionMatrix.elements[9]=-(view.rise||0)
 cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert()
 held(view,wide)
 let u=post.uniforms
 lights.lantern.intensity=3.1+ending*4.5
 lights.sunrise.intensity=ending*2.69
 lights.moon.intensity=2.69-.819*ending
 lights.sky.intensity=.23+.28*ending
 u.examining.value=view.exam?1:0
 u.cover.value=wide;u.tilt.value=h;u.motion.value=a;u.timer.value=time;u.exposure.value=opts.exposure;u.finished.value=ending
 if(dirty)renderer.shadowMap.needsUpdate=true
 if(DEBUG&&window.skip){scene.updateMatrixWorld();cam.updateMatrixWorld();return}
 const reflected=brighten()
 renderer.setRenderTarget(target);renderer.render(scene,cam)
 for(let [mesh,base] of reflected)mesh.material=base
 renderer.setRenderTarget(null);renderer.render(screen,postCam)
}
