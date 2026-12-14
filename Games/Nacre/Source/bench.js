// The hand lens, key and ship use the same meshes that fit in the cabinet.
// A second assembly shares their geometry so looking around a part never mutates the original.
import {T,P,spin,scene,clamp} from './engine'
const pivot=new T.Group(),shell=new T.Group()
pivot.add(shell)
pivot.position.set(0,4.83,0)
let state=null
export function inspect(name){
 if(!name){
  scene.remove(pivot);shell.clear()
  spin.visible=P.ground.visible=true
  state=null;return
 }
 let [id,rx,rz,tilt,angle]={
  key:['winder',0,-1.29,-.36,.21],
  loupe:['loupe',0,.26,-.18,-.16],
  boat:['junk',-Math.PI/2,0,.193,-.34]
 }[name]
 let object=P[id].clone()
 object.visible=true
 object.position.set(0,0,0);object.scale.setScalar(1)
 object.rotation.set(rx,0,rz)
 let box=new T.Box3().setFromObject(object,true)
 object.position.sub(box.getCenter(new T.Vector3()))
 shell.clear();shell.add(object)
 spin.visible=P.ground.visible=false
 scene.add(pivot)
 state={tilt,angle,scale:1,width:box.getSize(new T.Vector3()).length()}
}
export function camera(){
 let {angle,tilt,scale,width}=state
 pivot.rotation.set(tilt,angle,0,'XYZ')
 let size=width*1.38*Math.max(1,innerHeight/innerWidth)*scale
 return {exam:true,a:0,h:0,x:0,y:4.83,z:0,size}
}
export function tumble(x,y){
 let k=4.29/Math.min(innerWidth,innerHeight)
 state.angle+=x*k;state.tilt+=y*k
}
export function closer(k){
 state.scale=clamp(state.scale*k,.34,1.55)
}

