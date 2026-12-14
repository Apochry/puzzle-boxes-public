import {P,T,mod,TAU,mix,clamp} from './engine'
import * as R from './logic.mjs'
// Warm particles follow seven rising paths from the enamel cups into the arch.
let stars,verts
function create(){
 verts=new T.BufferAttribute(new Float32Array(7*32*3),3)
 let g=new T.BufferGeometry()
 g.setAttribute('position',verts)
 const mat=new T.ShaderMaterial({
  transparent:true,depthWrite:false,blending:T.AdditiveBlending,
  uniforms:{time:{value:0},scale:{value:1000}},
  vertexShader:`
   varying float alpha;
   uniform float time,scale;
   void main(){
    vec4 p=modelViewMatrix*vec4(position,1.);
    gl_Position=projectionMatrix*p;
    float i=float(gl_VertexID);
    float b=fract(i*.61803+time*.137);
    float bright=pow(.5+.5*sin(i*441.+time*3.8),2.);
    alpha=(.26+.73*bright)*smoothstep(.0,.12,b)*(1.-smoothstep(.72,1.,b))*smoothstep(0.,2.6,time);
    gl_PointSize=clamp(scale*(.17+.27*bright)/(-p.z),1.,59.);
   }`,
  fragmentShader:`
   varying float alpha;
   void main(){
    vec2 d=abs(gl_PointCoord-.5)*2.;
    float radius=length(d);
    float edges=exp(-40.*min(d.x,d.y))*exp(-5.*radius);
    float falloff=2.1*exp(-14.*radius)+.24*exp(-4.*radius)+edges;
    gl_FragColor=vec4(vec3(1.,.653,.213)*1.74,alpha*falloff);
   }`
 })
 stars=new T.Points(g,mat);stars.frustumCulled=false;P.case.add(stars)
}
export function thaw(t){
 if(!stars&&t>0)create()
 if(!stars)return
 stars.visible=t>0
 if(t<=0)return
 stars.material.uniforms.time.value=t
 stars.material.uniforms.scale.value=innerHeight*Math.min(devicePixelRatio,2)
 for(let i=0;i<verts.count;i++){
  let n=i%7,r=n===6?0:1.637,b=n*TAU/6,f=mod(i*.61803+t*.137,1)
  let theta=f*6.02+b+Math.sin(i*31)*.62
  let w=clamp(f*3.48,0,1),spread=(.486+1.977*f)*(.85+.39*Math.sin(i*552))
  let x=r*Math.sin(b),y=r*Math.cos(b)
  verts.setXYZ(i,mix(x,spread*Math.cos(theta),w),mix(y,7.257+spread*Math.sin(theta),f*f*(3-2*f)),7.239+f*(5.54+.769*Math.cos(i*518)))
 }
 verts.needsUpdate=true
 P.head.rotation.y=.117-.245*Math.sin(Math.PI*clamp((t-4)/6.99,0,1))**2
 P.head.rotation.z=.561+.336*Math.sin(Math.PI*clamp((t-3)/10.21,0,1))**2
 for(let i=0;i<5;i++){
  let a=0
  R.tune.forEach((c,j)=>{if(i===c){let u=clamp((t-1.4-j*.66)/.959,0,1);a+=.492*Math.sin(TAU*u)*Math.sin(Math.PI*u)}})
  P['chime'+i].rotation.x=-Math.PI/2+a
 }
}
