# Generate Blender meshes, split normals, emit compressed indexed geometry for offline player
manifest=dict(parts=meta,palette=palette,meshes=[])
blob=bytearray()
tris=0
for (part,m),(v,f) in buf.items():
 mesh=bpy.data.meshes.new(part+' '+m)
 mesh.from_pydata(v,[],f)
 mesh.update()
 mesh.set_sharp_from_angle(angle=.57)
 mesh.shade_smooth()
 ob=bpy.data.objects.new(mesh.name,mesh)
 bpy.context.collection.objects.link(ob);ob.parent=parts[part]
 mesh.materials.append(mats[m])
 if part.startswith(('thread','legend')) or part.startswith('tier') and not part.endswith('_0'):ob.hide_render=True;ob.hide_viewport=True
 mesh.calc_loop_triangles()
 idx=np.empty(len(mesh.loop_triangles)*3,dtype=np.int32)
 mesh.loop_triangles.foreach_get('loops',idx)
 norms=np.empty(len(mesh.loops)*3,dtype=np.float32);mesh.corner_normals.foreach_get('vector',norms)
 vi=np.empty(len(mesh.loops),dtype=np.int32);mesh.loops.foreach_get('vertex_index',vi)
 pos=np.asarray(v,dtype=np.float32)[vi]
 data=np.concatenate([np.round(pos*10000).astype('<i4').view('u1').reshape(-1,12),np.round(norms.reshape(-1,3)*126).astype('i1').view('u1'),np.zeros((len(vi),1),'u1')],axis=1)
 unique,inv=np.unique(data.view('|V16').ravel(),return_inverse=True)
 blob.extend(unique.tobytes());blob.extend(inv.ravel()[idx].astype('<u4').tobytes())
 manifest['meshes'].append((part,m,len(unique),len(idx)))
 tris+=len(idx)//3
manifest['copies']=replicas
for key,src in replicas:
 for srcmesh in list(parts[src].children):
  if srcmesh.type=='MESH':
   o=srcmesh.copy();o.data=srcmesh.data
   bpy.context.collection.objects.link(o);o.parent=parts[key]
# Studio preview lights for Blender
def lamp(loc,power,col,size):
 bpy.ops.object.light_add(type='AREA',location=loc)
 ob=bpy.context.object;ob.data.energy=power;ob.data.color=col;ob.data.shape='DISK';ob.data.size=size
 ob.rotation_euler=(Vector((0,0,2.5))-ob.location).to_track_quat('-Z','Y').to_euler()
lamp((-6,-6,9),1370,(1,.7,.4),5)
lamp((5,3,9),1600,(.43,.66,1),4)
lamp((4,-7,5),460,(1,.82,.64),5)
bpy.ops.object.camera_add(location=(5.7,-18.6,9.96))
cam=bpy.context.object;cam.rotation_euler=(Vector((0,0,2.55))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.lens=56
bpy.context.scene.camera=cam
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active;sp.overlay.show_overlays=False;sp.region_3d.view_perspective='CAMERA';sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True
exec(compile(open('studio.py', encoding='utf-8-sig').read(),'studio.py','exec'))
for i in range(2):
 ob=parts['plate'+str(i)];ob.parent=parts['desk'+str(3-2*i)];ob.location=(0,0,.165);ob.rotation_euler=(0,0,0)
for j,hour in enumerate([9,5,3]):parts['dial'+str(j)].rotation_euler.z=-hour*T/12
for j,val in enumerate(art['rails']):parts['switch'+str(j)].rotation_euler.z=H if val==2 else 0
for j,i in enumerate([3,5,4,2,1,6,0]):
 x,y=budxy(j);parts['bud'+str(i)].location=(x,y,.273)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Rime.blend'),compress=True)
b=json.dumps(manifest,separators=(',',':')).encode()
b+=b' '*(-len(b)%4)
with open('case.bin','wb') as file:file.write(zlib.compress(struct.pack('<I',len(b))+b+blob,5))
print('Cabinet:',tris,'triangles',len(blob),'bytes')



