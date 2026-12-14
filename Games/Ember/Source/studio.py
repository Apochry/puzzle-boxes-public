# Native, fully packed Blender look development for stills and edits.
from pathlib import Path
scn=bpy.context.scene
scn.render.engine='CYCLES'
scn.cycles.samples=48
scn.cycles.use_denoising=True
scn.cycles.max_bounces=5
scn.render.resolution_x=1920
scn.render.resolution_y=1080
scn.render.resolution_percentage=100
scn.render.image_settings.file_format='PNG'
scn.render.filepath='//Ember.png'
scn.view_settings.view_transform='AgX'
scn.view_settings.look='AgX - Medium High Contrast'
scn.view_settings.exposure=.045
cam.location=(-5.14,-30.871,11.52)
cam.data.lens=38
cam.rotation_euler=(Vector((0,0,5.99))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.dof.use_dof=True
cam.data.dof.focus_distance=(cam.location-Vector((0,-1.66,4.72))).length
cam.data.dof.aperture_fstop=2.4
world=scn.world=bpy.data.worlds.new('The lamplighter at dusk')
world.use_nodes=True
nodes=world.node_tree.nodes;link=world.node_tree.links.new
nodes.clear()
def add(k,x,y):
 a=nodes.new(k);a.location=(x,y);return a
def pic(path):
 image=bpy.data.images.load(str(path));image.pack();return image
env=add('ShaderNodeTexEnvironment',-520,220)
env.image=pic(Path(bpy.utils.system_resource('DATAFILES'))/'studiolights'/'world'/'studio.exr')
bg=add('ShaderNodeBackground',-170,240)
link(env.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.77
tex=add('ShaderNodeTexImage',-520,-140)
tex.image=pic(Path.cwd()/'room.png')
tex.interpolation='Cubic'
link(add('ShaderNodeTexCoord',-804,-110).outputs['Window'],tex.inputs[0])
bg2=add('ShaderNodeBackground',-170,-96)
link(tex.outputs[0],bg2.inputs[0]);bg2.inputs[1].default_value=.58
selector=add('ShaderNodeMixShader',130,220)
link(add('ShaderNodeLightPath',-168,587).outputs['Is Camera Ray'],selector.inputs[0])
link(bg.outputs[0],selector.inputs[1]);link(bg2.outputs[0],selector.inputs[2])
link(selector.outputs[0],add('ShaderNodeOutputWorld',374,232).inputs['Surface'])
for k,mat in mats.items():
 mat.use_nodes=True;nodes=mat.node_tree.nodes;link=mat.node_tree.links.new
 nodes.clear()
 pbr=add('ShaderNodeBsdfPrincipled',297,320)
 link(pbr.outputs[0],add('ShaderNodeOutputMaterial',611,308).inputs['Surface'])
 pbr.inputs['Metallic'].default_value=mat.metallic
 pbr.inputs['Roughness'].default_value=mat.roughness
 factor=list(mat.diffuse_color)
 if k=='crystal':
  pbr.inputs['Transmission Weight'].default_value=.79
  pbr.inputs['IOR'].default_value=1.492
 if k in [A,'lamp','milk','coral','topaz','flame']:
  pbr.inputs['Emission Color'].default_value=factor
  pbr.inputs['Emission Strength'].default_value=2.1
 if k in [E,N,W,R]:
  pbr.inputs['Coat Weight'].default_value=.23
  pbr.inputs['Coat Roughness'].default_value=.24
 noise=add('ShaderNodeTexNoise',-601,244)
 pos=add('ShaderNodeTexCoord',-1103,323)
 ic=add('ShaderNodeVectorMath',-871,221);ic.operation='MULTIPLY'
 ic.inputs[1].default_value=(1,14,13) if k==W else (1,1,1)
 link(pos.outputs['Object'],ic.inputs[0]);link(ic.outputs[0],noise.inputs[0])
 noise.inputs['Scale'].default_value=2.55 if k==W else 8
 noise.inputs['Detail'].default_value=6
 noise.inputs['Roughness'].default_value=.67
 noise.inputs['Distortion'].default_value=.22 if k==W else .09
 color=add('ShaderNodeValToRGB',-229,373)
 link(noise.outputs['Fac'],color.inputs[0])
 for j,item in enumerate(color.color_ramp.elements):
  item.position=[.279,.73][j]
  amp=[.17,1.52][j] if k==W else [.42,1.25][j]
  item.color=[v*amp for v in factor[:3]]+[1]
 link(color.outputs['Color'],pbr.inputs['Base Color'])
 fine=add('ShaderNodeTexNoise',-579,-185)
 link(ic.outputs[0],fine.inputs[0]);fine.inputs['Scale'].default_value=112 if k!=W else 11
 fine.inputs['Detail'].default_value=3
 bump=add('ShaderNodeBump',-181,-170)
 bump.inputs['Strength'].default_value=.24
 bump.inputs['Distance'].default_value=.0034 if k==W else .002
 link(fine.outputs['Fac'],bump.inputs['Height'])
 link(bump.outputs[0],pbr.inputs['Normal'])
for ob in bpy.context.selected_objects:ob.select_set(False)
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  space=a.spaces.active;space.shading.type='SOLID';space.shading.studio_light='paint.sl';space.shading.cavity_type='WORLD';space.shading.show_specular_highlight=True
  space.region_3d.view_camera_zoom=13
  space.shading.show_shadows=True
  space.shading.show_object_outline=False




