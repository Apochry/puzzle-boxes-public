import * as T from 'three'
export {T}
export const $=s=>document.getElementById(s), TAU=Math.PI*2, clamp=(a,b,c)=>Math.max(b,Math.min(c,a)),mix=(a,b,t)=>a+(b-a)*t,mod=(x,n)=>((x%n)+n)%n
export const data={},P={},V=T.Vector3,scene=new T.Scene(),cam=new T.PerspectiveCamera(29,1,.35,72),root=new T.Group(),spin=new T.Group()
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
  if(z<.1&&x>.52&&Math.abs(y-.27)<.47&&Math.abs(Math.sin((z+.36)*17))>.17&&Math.abs(y-.11)>.027)light([.38,.78,1],13)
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
// Indirect light inside the cabinet follows the actual opening of the lid and staves.
const shutters=new T.Vector4(),roof=new T.Vector3()
function finish([col,metalness,roughness],k,noise){
 let m=new T.MeshStandardMaterial({color:'#'+col,metalness,roughness})
 m.name=k
 if(['lamp','aqua','milk','coral'].includes(k)){m.emissive.copy(m.color);m.emissiveIntensity=k=='lamp'?2.4:k=='coral'?2.05:1.25}
 let kind=k=='wood'?1:k=='leather'?2:metalness>.6?3:['pearl','opal','pool','azure','iris','carmine','fern','enamel','ruby'].includes(k)?4:0
 m.onBeforeCompile=s=>{
  s.uniforms.grain={value:noise};s.uniforms.shutters={value:shutters};s.uniforms.roof={value:roof}
  s.vertexShader='uniform vec4 shutters; uniform vec3 roof; varying float enclosure; varying vec3 pnt; varying vec3 nor;\n'+s.vertexShader.replace('#include <begin_vertex>',`
    #include <begin_vertex>
    pnt=position;nor=normal;
    vec3 wp=(modelMatrix*vec4(position,1.)).xyz;
    float radius=length(wp.xz);
    vec2 dir=vec2(dot(roof.xy,wp.xz),dot(vec2(-roof.y,roof.x),wp.xz))/max(.001,radius);
    vec4 facing=max(vec4(dir.y,dir.x,-dir.y,-dir.x),vec4(0.));
    facing*=facing;facing*=facing;
    float aperture=dot(facing,shutters)/max(.001,dot(facing,vec4(1.)));
    float daylight=roof.z*(.11+.89*smoothstep(.78,3.86,wp.y));
    float inside=(1.-smoothstep(2.51,2.872,radius))*smoothstep(.73,.91,wp.y)*(1.-smoothstep(3.99,4.005,wp.y));
    enclosure=1.-.934*inside*(1.-daylight)*(1.-aperture);
  `)
  s.fragmentShader='varying float enclosure; uniform sampler2D grain; varying vec3 pnt; varying vec3 nor;\n#define KIND '+kind+'\n'+s.fragmentShader.replace('#include <roughnessmap_fragment>',`
   #include <roughnessmap_fragment>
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
   roughnessFactor+=grit*.157+scratch*.53+(oxide-.5)*.28;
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
 m.customProgramCacheKey=()=>String(kind)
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
  let o=new T.Mesh(g,materials[k]);o.receiveShadow=true;o.castShadow=part!='table';P[part].add(o)
 }
 // table remains fixed as the instrument turns
 scene.add(spin);spin.add(root);root.rotation.x=-Math.PI/2
 let ground=new T.Group();ground.rotation.x=-Math.PI/2;ground.add(P.table);scene.add(ground)
 // Contact shadow under the cabinet
 let c=canvas(512,512,(ctx)=>{ctx.shadowColor='black';ctx.shadowBlur=43;ctx.fillStyle='black';ctx.beginPath();ctx.arc(256,256,193,0,Math.PI*2);ctx.fill()})
 let sh=new T.Mesh(new T.PlaneGeometry(8.36,8.36),new T.MeshBasicMaterial({map:c,transparent:true,opacity:.89,depthWrite:false}))
 sh.position.z=.013;root.add(sh);P.shade=sh;P.ground=ground
}
function studio(){
 scene.environment=workshop();scene.environmentIntensity=.51
 let key=new T.DirectionalLight(0xffdeb2,1.64);key.position.set(-6,10,5)
 key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.normalBias=.012;key.shadow.bias=-.00021
 Object.assign(key.shadow.camera,{left:-6.7,right:6.7,top:9,bottom:-6,near:.45,far:24})
 scene.add(key)
 let moon=new T.DirectionalLight(0x84ffea,2.16);moon.position.set(6,6,-4);scene.add(moon)
 let fill=new T.PointLight(0xffb669,11,16);fill.position.set(-4,4,6);scene.add(fill)
 let sky=new T.HemisphereLight(0xffe9c1,0x97bccf,.23);scene.add(sky)
 lights={key,moon,fill,sky}
}
const shader=`
uniform sampler2D mv,dep,bg;
uniform float aspect,tilt,motion,timer,finished,exposure,aa,cover;
uniform vec2 size;
varying vec2 v;
float dist(vec2 u){
 float d=texture2D(dep,u).x;
 return .35*72./(72.-d*71.65);
}
vec3 viewPoint(vec2 uv,float z){
 return vec3((uv-.5)*vec2(aspect,1.)*.51723,-1.)*z;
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
 vec2 u=(v-.5)*vec2(min(1.,aspect/1.778),min(1.,1.778/aspect))*.99+.5+vec2(.004*sin(motion),-.019*tilt);
 vec3 room=textureLod(bg,u,1.04).rgb*1.11;
 float rd=hash(gl_FragCoord.xy);
 vec4 obj=texture2D(mv,v);
 float z=dist(v);vec3 p=viewPoint(v,z);
 vec3 dn=normalize(cross(dFdx(p),dFdy(p)));
 if(z<70. && aa>.5) obj.rgb*=occlusion(z,p,dn,rd);
 // Shifting light in the conservatory, raindrops down the tall panes.
 float sec=timer*.001;
 if(obj.a<.999){
  float flame=sin(sec*3.72)+.39*sin(sec*7.9)+.68*sin(sec*5.48+.94);
  float dd=length((u-vec2(.078,.57))*vec2(1.73,1.));
  room+=vec3(1.,.271,.061)*(.018+.0074*flame)*exp(-dd*14.);
  if(u.x>.64 && u.y>.4){
   vec2 p=vec2(u.x*216.,u.y*3.6);
   float s=hash(vec2(floor(p.x),.921));
   p.y+=s*123.+sec*(.21+1.43*s);
   vec2 q=fract(p);
   float d=abs(q.x-.5-.093*sin(q.y*8.+s));
   float streak=(1.-smoothstep(0.,.08,d))*exp(-q.y*7.)*smoothstep(0.,.018,q.y);
   room+=vec3(.26,.8,.88)*streak*s*s*min(.17,room.g*2.)*smoothstep(.4,.73,u.y);
  }
  for(int i=0;i<2;i++){
   vec2 p=u*vec2(19.,10.7)*float(1+i);
   p+=vec2(.111*sin(.37*sec+u.y*6.87)+sec*.053,-.068*sec);
   vec2 id=floor(p);
   float j=hash(id+float(i)*.81);
   vec2 d=fract(p)-.5+vec2(.239*sin(j*6.+sec*.301),.208*cos(j*38.+sec*.19));
   float mote=exp(-dot(d,d)*1271.)*pow(j,5.)*pow(.5+.5*sin(sec*.831+21.*j),2.);
   room+=mix(vec3(1.,.59,.16),vec3(.5,1.,.84),u.x)*mote*.43;
  }
 }
 vec3 col=room*(1.-obj.a)+obj.rgb;
 float beam=.054*smoothstep(.45,1.,v.y)*smoothstep(.05,.8,v.x)*(1.-smoothstep(.02,1.,obj.a));
 col+=beam*vec3(.255,.765,.734)*(.7+.3*sin(v.x*74.-v.y*52.));
 vec3 glow=vec3(0.);
 for(int i=2;i<7;i++){
  vec3 b=textureLod(mv,v,float(i)).rgb;
  glow+=max(vec3(0),b-.58)*.079;
 }
 col=col+glow;
 col*=exposure;
 float vign=length((v-.5)*vec2(1.06,1.17));
 col*=1.-.93*smoothstep(.26,.80,vign);
 col=mix(col,col*vec3(1.14,.93,.76)+vec3(.05,.022,.006),finished);
 col=max(col,vec3(0));
 col=col*(2.51*col+.03)/(col*(2.43*col+.59)+.14);
 col=pow(max(col,vec3(.0)),vec3(.45454));
 col+=.022*(rd-.5);
 col+=vec3(.006,.011,.017);
 gl_FragColor=vec4(col,1.);
}`
export const opts={exposure:.61,quality:1}
export async function init(){
 renderer=new T.WebGLRenderer({canvas:$('world'),antialias:false,alpha:false,powerPreference:'high-performance'})
 renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap
 renderer.setClearColor(0x000000,0)
 renderer.shadowMap.autoUpdate=false
 let room=await image('room')
 background=new T.Texture(room);background.colorSpace=T.SRGBColorSpace;background.needsUpdate=true
 await model();studio()
 screen=new T.Scene();postCam=new T.OrthographicCamera(-1,1,1,-1,0,1)
 post=new T.ShaderMaterial({vertexShader:'varying vec2 v; void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:shader,depthTest:false,depthWrite:false,
 uniforms:Object.fromEntries(Object.entries({mv:null,dep:null,bg:background,size:new T.Vector2(),aspect:1,timer:0,tilt:0,motion:0,finished:0,exposure:1,aa:1,cover:1}).map(([k,value])=>[k,{value}]))})
 screen.add(new T.Mesh(new T.PlaneGeometry(2,2),post))
 resize()
}
export function resize(){
 let w=innerWidth,h=innerHeight,s=Math.min(opts.quality===2?Math.max(1.5,devicePixelRatio):devicePixelRatio,Math.sqrt((opts.quality==2?4500000:opts.quality?2470000:1050000)/(w*h)))
 renderer.setSize(Math.round(w*s),Math.round(h*s),false)
 cam.aspect=w/h;cam.updateProjectionMatrix()
 lights.key.shadow.mapSize.setScalar([1024,2048,3072][opts.quality]);if(lights.key.shadow.map){lights.key.shadow.map.dispose();lights.key.shadow.map=null}if(target)target.dispose()
 target=new T.WebGLRenderTarget(Math.round(w*s),Math.round(h*s),{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter,samples:opts.quality?4:0,depthTexture:new T.DepthTexture(Math.round(w*s),Math.round(h*s))})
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
export function render(view,time,dirty){
 let {a,h,y,z,size,shift,ending}=view
 let d=size/(.51723*(view.wide||1))
 let fov=T.MathUtils.radToDeg(2*Math.atan(.258615*(view.wide||1)))
 if(cam.fov!==fov){cam.fov=fov;cam.updateProjectionMatrix()}
 spin.rotation.y=-a
 const open=i=>clamp((P['door'+i].rotation.x-Math.PI/2)*1.35,0,1)
 if(!P.foot.visible)shutters.set(1,1,1,1)
 else shutters.set(open(0),open(1),open(2),open(3))
 roof.set(Math.cos(a),Math.sin(a),P.collar.visible?clamp((P.collar.position.z-4.007)/1.84,0,1):1)
 cam.position.set(0,y+d*Math.sin(h),z+d*Math.cos(h))
 cam.rotation.set(-h,0,0)
 cam.projectionMatrix.elements[8]=-shift;cam.projectionMatrix.elements[9]=-(view.rise||0)
 cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert()
 let u=post.uniforms
 u.tilt.value=h;u.motion.value=a;u.timer.value=time;u.exposure.value=opts.exposure;u.finished.value=ending
 if(dirty)renderer.shadowMap.needsUpdate=true
 if(DEBUG&&window.skip){scene.updateMatrixWorld();cam.updateMatrixWorld();return}
 renderer.setRenderTarget(target);renderer.render(scene,cam)
 renderer.setRenderTarget(null);renderer.render(screen,postCam)
}
