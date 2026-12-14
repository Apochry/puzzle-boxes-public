import os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def run(n):
 exec(compile(open(n+'.py',encoding='utf-8-sig').read(),n+'.py','exec'),globals())
from mathutils.bvhtree import BVHTree
for file in ('foundry','ornament','craft','chest','sea','whales','moon'):run(file)
bpy.context.view_layer.update()
def tree(names,skip=[]):
 vertices=[];faces=[]
 for (name,m),(v,f) in buf.items():
  if name not in names or m in skip:continue
  start=len(vertices);matrix=parts['lid'].matrix_world.inverted()@parts[name].matrix_world
  vertices.extend([matrix@Vector(p) for p in v])
  faces.extend([tuple(index+start for index in tup) for tup in f])
 return BVHTree.FromPolygons(vertices,faces),vertices,faces
beach=tree(['lid','moon','atlas'])[0]
for t in [-1,-.5,0,.5,1]:
 parts['singer'].rotation_euler.y=.057+.048*t
 parts['singerTail'].rotation_euler.y=.068*t
 for s in [-1,1]:parts['singerFin'+str(s)].rotation_euler.x=-s*.122*t
 bpy.context.view_layer.update()
 for sub in ['','Fin-1','Fin1','Tail']:
  whale,v,f=tree(['singer'+sub])
  hits=[(j,k) for j,k in whale.overlap(beach) if abs(v[f[j][0]][0]+.116)>.206]
  if hits:
   print(t,sub,len(hits),np.round([v[f[j][0]] for j,k in hits[::len(hits)//9+1]],3))
  else:print(t,sub,'clear')
