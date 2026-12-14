import os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def run(n):
 exec(compile(open(n+'.py',encoding='utf-8-sig').read(),n+'.py','exec'),globals())
config=sys.argv[sys.argv.index('--')+1:]
for file in ('foundry','ornament','craft','chest','sea','whales','moon','tide','tools','mural','tumbler','ends','isles','nocturne','jack','sight','refine','mounts','interior'):
 if os.path.exists(file+'.py'):run(file)
src=open('pour.py',encoding='utf-8-sig').read().split('bpy.context.preferences.filepaths')[0]
exec(compile(src,'pour.py','exec'),globals())
scene=bpy.context.scene
scene.render.resolution_percentage=57
scene.cycles.samples=7
cam.data.dof.use_dof=False
for c in config:
 name,*par=c.split(',')
 if os.path.exists('Studies/'+name+'.py'):run('Studies/'+name)
 a,b,h,x,y,z,length=map(float,par[:7])
 cam.location=(a,b,h)
 cam.rotation_euler=(Vector((x,y,z))-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.data.lens=length
 scene.render.filepath=os.path.abspath('Studies/'+name+'.png')
 bpy.ops.render.render(write_still=True)
print('DONE',tris)
