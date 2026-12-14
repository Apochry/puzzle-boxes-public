import {P,T,mod,TAU,mix,clamp} from './engine'
// Sparks climb from the lantern while maple leaves drift down around the box.
let sparks,leaves,sv,lv
const N=90,L=70,lamp=[-3,1.75,8.1]
function points(n,vertex,fragment,blending){
 let attr=new T.BufferAttribute(new Float32Array(n*3),3),g=new T.BufferGeometry()
 g.setAttribute('position',attr)
 const mat=new T.ShaderMaterial({transparent:true,depthWrite:false,blending,uniforms:{time:{value:0},scale:{value:1000}},vertexShader:vertex,fragmentShader:fragment})
 let p=new T.Points(g,mat);p.frustumCulled=false;P.case.add(p)
 return [p,attr]
}
function create(){
 ;[sparks,sv]=points(N,`
   varying float alpha;
   uniform float time,scale;
   void main(){
    vec4 p=modelViewMatrix*vec4(position,1.);
    gl_Position=projectionMatrix*p;
    float i=float(gl_VertexID);
    float b=fract(i*.61803+time*.21);
    float bright=pow(.5+.5*sin(i*441.+time*6.3),2.);
    alpha=(.3+.7*bright)*smoothstep(0.,.08,b)*(1.-smoothstep(.55,1.,b))*smoothstep(0.,2.,time);
    gl_PointSize=clamp(scale*(.08+.16*bright)/(-p.z),1.,40.);
   }`,`
   varying float alpha;
   void main(){
    float r=length(gl_PointCoord-.5)*2.;
    gl_FragColor=vec4(vec3(1.,.55,.16)*1.8,alpha*(2.*exp(-12.*r)+.2*exp(-3.*r)));
   }`,T.AdditiveBlending)
 ;[leaves,lv]=points(L,`
   varying float alpha,turn,hue;
   uniform float time,scale;
   void main(){
    vec4 p=modelViewMatrix*vec4(position,1.);
    gl_Position=projectionMatrix*p;
    float i=float(gl_VertexID);
    float b=fract(i*.381966+time*.045);
    turn=time*(.6+fract(i*.37))*(mod(i,2.)*2.-1.)+i;
    hue=fract(i*.7548);
    alpha=smoothstep(0.,.06,b)*(1.-smoothstep(.85,1.,b))*smoothstep(1.,4.,time);
    gl_PointSize=clamp(scale*(.32+.18*fract(i*.913))/(-p.z),2.,70.);
   }`,`
   varying float alpha,turn,hue;
   void main(){
    vec2 q=gl_PointCoord-.5;
    float c=cos(turn),s=sin(turn);
    q=vec2(c*q.x-s*q.y,s*q.x+c*q.y)*2.2;
    float a=atan(q.x,q.y),r=length(q);
    float lobes=.55+.38*pow(abs(cos(a*2.5)),3.)+.12*abs(cos(a*12.5));
    float shape=1.-smoothstep(lobes-.06,lobes,r);
    shape*=step(-.75,q.y)+step(abs(q.x),.04)*step(q.y,-.6)*step(-1.,q.y);
    float vein=1.-.35*smoothstep(.05,0.,abs(q.x))*step(-.6,q.y);
    vec3 col=mix(vec3(.72,.12,.05),vec3(.95,.55,.1),hue)*vein;
    if(shape*alpha<.02)discard;
    gl_FragColor=vec4(col,shape*alpha);
   }`,T.NormalBlending)
}
export function embers(t){
 if(!sparks&&t>0)create()
 if(!sparks)return
 sparks.visible=leaves.visible=t>0
 if(t<=0)return
 for(let p of [sparks,leaves]){p.material.uniforms.time.value=t;p.material.uniforms.scale.value=innerHeight*Math.min(devicePixelRatio,2)}
 for(let i=0;i<N;i++){
  let f=mod(i*.61803+t*.21,1),w=Math.sin(i*91.7)*TAU,r=.1+1.3*f*f
  sv.setXYZ(i,lamp[0]+r*Math.cos(w+f*3),lamp[1]+r*Math.sin(w+f*3),lamp[2]+f*5.2)
 }
 for(let i=0;i<L;i++){
  let f=mod(i*.381966+t*.045,1),u=Math.sin(i*12.9898)*43758.5453,v=Math.sin(i*78.233)*12345.678
  u=u-Math.floor(u);v=v-Math.floor(v)
  let x=mix(-8,8,u)+.9*Math.sin(t*.7+i),y=mix(-6,6,v)+.6*Math.cos(t*.5+i*1.7)
  lv.setXYZ(i,x,y,mix(14,.2,f))
 }
 sv.needsUpdate=lv.needsUpdate=true
}
