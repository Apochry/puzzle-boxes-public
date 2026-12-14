await page.locator('#start').click()
await page.waitForTimeout(1400)
await page.evaluate(()=>{
 const {T,P,root,load,see}=test
 load({pin:1,posts:[1,1,1,1]})
 see({a:.785,h:.03,y:1.57,z:2.98,size:2.8})
 root.updateWorldMatrix(true,true)
 const meshes=['door','return','sill'].flatMap(n=>[0,1,2,3].flatMap(i=>P[n+i].children.filter(o=>o.isMesh&&o.material.name==='wood')))
 console.log('Wood panels',meshes.length)
 const ray=new T.Raycaster(),v=new T.Vector3(),p=new T.Vector3(),local=new T.Matrix4().copy(root.matrixWorld).invert()
 let misses=0,n=0,min=99
 for(let z of [.725,.89,1.017,1.0399,1.0401,1.07,1.21,2.4,3.988,4.006]){
 let count=0
 for(let k=0;k<720;k++){
 let a=(k+.017)*Math.PI/360
 for(let angle of [-.39,0,.39]){
 let b=a+angle
 let from=root.localToWorld(p.set(4.1*Math.sin(a),-4.1*Math.cos(a),z))
 let to=root.localToWorld(v.set(4.1*Math.sin(a)-Math.sin(b),-4.1*Math.cos(a)+Math.cos(b),z))
 ray.set(from,to.sub(from).normalize());ray.far=2.42
 let hits=ray.intersectObjects(meshes,false);n++
 if(!hits.length){if(count++<2)console.log('miss',z,k,angle);misses++}
 }}
 if(count)console.log('count at height',z,count)
 }
 for(let o of meshes.filter(m=>m.parent===P.door0||m.parent===P.return0)){
 let pos=o.geometry.attributes.position
 for(let i=0;i<pos.count;i++){
 v.fromBufferAttribute(pos,i).applyMatrix4(o.matrixWorld).applyMatrix4(local)
 for(let step=0;step<=96;step++){
 let b=(Math.PI/2+.104)*step/96,d=2.96+(-v.y-2.96)*Math.cos(b)+(v.z-1.04)*Math.sin(b)
 min=Math.min(min,Math.hypot(Math.abs(v.x)-2.962/Math.SQRT2,d-2.962/Math.SQRT2))
 }
 }}
 console.log('Shots',n,'missed',misses,'Minimum distance to post center',min)
 if(misses||min<.264)throw Error('Seam check failed')
 const parts=(name,mat)=>P[name].children.filter(o=>o.isMesh&&o.material.name===mat)
 const inner=[...parts('canopy','wood'),...parts('chassis','iron'),...parts('canopy','iron'),...[0,1,2,3].flatMap(i=>parts('panel'+i,'iron'))]
 const outer=meshes.concat(parts('foot','wood'),parts('collar','iron'))
 function check(objects,r,z,end,dz,bend){
   let count=0
   for(let k=0;k<720;k++){
    let a=(k+.231)*Math.PI/360,b=a+bend
    let from=root.localToWorld(p.set(r*Math.sin(a),-r*Math.cos(a),z))
    let to=root.localToWorld(v.set(r*Math.sin(a)-end*Math.sin(b),-r*Math.cos(a)+end*Math.cos(b),z+dz))
    ray.set(from,to.sub(from).normalize());ray.far=Math.hypot(end,dz)
    let hits=ray.intersectObjects(objects,false);n++
    if(!hits.length){if(count++<1)console.log('miss',z,k,dz,bend);misses++}
   }
 }
 for(let turn of [-.21,0,.21]){
  for(let z of [.986,1.0309,1.0311,1.1,2.1,3.774,3.7859,3.7861])check(inner,2.58,z,1.36,0,turn)
  for(let dz of [-.38,.38]){
   for(let z of [1.031,3.786])check(inner,2.58,z-.55*dz,1.36,dz,turn)
   for(let z of [.728,1.04,4.007])check(outer,4.1,z-.57*dz,2.38,dz,turn)
  }
 }
 console.log('Combined checks',n,'misses',misses)
 if(misses)throw Error('Join failed')
})
await shot('returns')
