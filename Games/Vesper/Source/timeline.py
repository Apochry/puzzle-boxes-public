"""Native mechanism study. Run with blender -b Vesper.blend -P timeline.py."""
import os, bpy, json, math, sys
from pathlib import Path
from mathutils import Vector, Quaternion
here=Path(__file__).resolve().parent
os.chdir(here)
scene=bpy.context.scene
bpy.context.preferences.filepaths.save_version=0
bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
scene.render.fps=24
scene.frame_start=1
scene.frame_end=960
scene.frame_set(1)
tracks=json.loads(Path('motion.json').read_text())
objects=bpy.data.objects
for key,seq in tracks.items():
 obj=objects[key]
 prev=None
 obj.rotation_mode='QUATERNION'
 for data,sl in [('location',slice(1,4)),('rotation_quaternion',slice(4,8)),('scale',slice(8,11))]:
  moves=any(row[sl]!=seq[0][sl] for row in seq[1:])
  for row in seq if moves else seq[:1]:
   value=row[sl]
   if data=='rotation_quaternion':
    value=Quaternion((value[3],*value[:3]))
    if prev and value.dot(prev)<0:value.negate()
    prev=value
   setattr(obj,data,value)
   if moves:obj.keyframe_insert(data_path=data,frame=row[0],group='Clockwork')
scene.frame_set(1)
def pack(filename):
 image=bpy.data.images.load(str(here/filename))
 image.pack()
 return image
# Engraving behind the travelling theatre.
bpy.ops.mesh.primitive_plane_add(size=2)
sheet=bpy.context.object
sheet.name='Silhouette screen'
sheet.parent=objects['stage']
sheet.location=(0,1.592,.093)
sheet.scale=(3.372,1.518,1)
mat=bpy.data.materials.new('Perfumed paper')
mat.use_nodes=True
nodes=mat.node_tree.nodes;link=mat.node_tree.links.new
bs=nodes.get('Principled BSDF')
node=nodes.new('ShaderNodeTexImage')
node.location=(-369,202);node.image=pack('screen.png')
link(node.outputs[0],bs.inputs['Base Color'])
link(node.outputs[0],bs.inputs['Emission Color'])
bs.inputs['Emission Strength'].default_value=.78
sheet.data.materials.append(mat)
# The two skies blend as the iris opens.
world=scene.world
nodes=world.node_tree.nodes;link=world.node_tree.links.new
night=next(n for n in nodes if n.type=='TEX_IMAGE')
morning=nodes.new('ShaderNodeTexImage')
morning.image=pack('dawn.png')
morning.location=(-528,-536)
background=night.outputs[0].links[0].to_node
link(night.inputs[0].links[0].from_socket,morning.inputs[0])
dissolve=nodes.new('ShaderNodeMixRGB')
dissolve.location=(-176,-440)
link(night.outputs[0],dissolve.inputs[1])
link(morning.outputs[0],dissolve.inputs[2])
link(dissolve.outputs[0],background.inputs[0])
for f,v in [(1,0),(869,0),(943,1)]:
 dissolve.inputs[0].default_value=v
 dissolve.inputs[0].keyframe_insert(data_path='default_value',frame=f)
for node in nodes:
 if node.type=='BACKGROUND' and node!=background:node.inputs[1].default_value=.355
for k,o in enumerate([o for o in objects if o.type=='LIGHT']):
 o.data.energy*=[.81,.74,.67][k]
 o.name=['Key  ·  brass','Rim  ·  moonlight','Fill  ·  gold'][k]
scene.view_settings.exposure=.05
# A satin finish on the fan softens the studio panel reflection in Cycles.
for k in ['enamel','malachite','ultra','lapis','viridian','mint']:
 if k in bpy.data.materials:
  shader=bpy.data.materials[k].node_tree.nodes.get('Principled BSDF')
  if shader:shader.inputs['Roughness'].default_value=.288
for loc,aim,power,tint in [((13,-2,6),(5.6,0,2.6),475,(1,.819,.667)),((-2,12,7),(0,4,2),306,(1,.748,.466))]:
 bpy.ops.object.light_add(type='AREA',location=loc)
 light=bpy.context.object
 light.name='Reflected lantern'
 light.data.shape='DISK'
 light.data.size=5.7
 light.data.color=tint
 light.data.energy=power
 light.rotation_euler=(Vector(aim)-light.location).to_track_quat('-Z','Y').to_euler()
# Lantern colours are represented with emitted light and redundant dot marks.
for k,pane in enumerate(([7,5,0,4,2,3,1,0,6],[6,5,0,6,2,3,1,4,7])):
 for j,n in enumerate(pane):
  if not n:continue
  name=('sample' if k else 'light')+str(j)
  o=next(ob for ob in objects[name].children if ob.type=='MESH' and ob.active_material.name=='slate')
  m=bpy.data.materials.new('Lantern enamel '+str(n))
  m.use_nodes=True
  rgb=(.9 if n&1 else .02,.72 if n&2 else .03,.92 if n&4 else .02,1)
  m.diffuse_color=rgb
  bs=m.node_tree.nodes.get('Principled BSDF')
  bs.inputs['Base Color'].default_value=rgb
  bs.inputs['Emission Color'].default_value=rgb
  bs.inputs['Emission Strength'].default_value=.73
  o.data.materials[0]=m
# Camera choreography. Separate shots are cut on consecutive frames.
camera=scene.camera
camera.name='Vesper  ·  Study camera'
camera.rotation_mode='QUATERNION'
camera.data.clip_end=150
camera.data.dof.aperture_fstop=1.57
def view(frame,p,q,lens=39,offset=-1.54):
 camera.location=p
 v=Vector(q)-Vector(p)
 rotation=v.to_track_quat('-Z','Y')
 if rotation.dot(camera.rotation_quaternion)<0:rotation.negate()
 camera.rotation_quaternion=rotation
 camera.data.lens=lens
 camera.data.dof.focus_distance=v.length+offset
 camera.keyframe_insert(data_path='location',frame=frame)
 camera.keyframe_insert(data_path='rotation_quaternion',frame=frame)
 camera.data.keyframe_insert(data_path='lens',frame=frame)
 camera.data.dof.keyframe_insert(data_path='focus_distance',frame=frame)
def move(start,end,description,p,q,lens,p2,q2,lens2,offset):
 scene.timeline_markers.new(description,frame=start)
 for t in range(start,end+1):
  u=(t-start)/(end-start)
  u=u*u*(3-2*u)
  view(t,Vector(p).lerp(Vector(p2),u),Vector(q).lerp(Vector(q2),u),lens+(lens2-lens)*u,offset)
move(1,131,'I   •   The court',(-6.165,-24.33,11.7),(0,0,4.361),35.7,(4.08,-22.6,13.5),(0,0,4.197),35.4,-1.72)
move(132,207,'II   •   Night screen',(17.87,-3.75,5.12),(5.75,0,2.67),45,(16.56,.31,3.22),(5.61,0,2.66),48,.01)
move(208,320,'III   •   The theatre',(-3.68,17.42,5.51),(0,3.21,2.79),41,(.67,15.25,11.84),(0,4.14,2.151),45,-.27)
move(321,497,'IV   •   The palace',(-7.15,-23.4,11.75),(0,0,4.02),34,(6.937,-22.9,16.18),(0,1.63,3.63),37,-2.06)
move(498,708,'V   •   The wards',(.024,-6.381,27.19),(0,0,3.991),39,(.024,-2.171,22.3),(0,0,4.024),55,.03)
move(709,787,'VI   •   The gates',(-.04,-3.49,22.653),(0,0,4.05),52,(-6.77,-17.776,21.11),(0,1.46,4.22),38,-1)
move(788,876,'VII   •   The lamp',(6.11,-14.331,10.051),(0,1.763,5.685),37,(-1.41,-12.562,9.294),(0,2.293,5.876),34.8,-.04)
move(877,960,'VIII   •   Daybreak',(-3.31,-10.296,8.39),(0,5.181,7.477),48,(1.94,-11.027,8.158),(0,5.29,7.344),44,.22)
scene.frame_set(1)
for ob in bpy.context.selected_objects:ob.select_set(False)
bpy.context.view_layer.objects.active=None
scene.name='Vesper  •  Palace of the Sunbird'
bpy.ops.wm.save_as_mainfile(filepath=str(here.parent/'Vesper.blend'),compress=True)
print('Study ready',len(objects),'objects,',len(tracks),'groups,',len(bpy.data.actions),'actions')

