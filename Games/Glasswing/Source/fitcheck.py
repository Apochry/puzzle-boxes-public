import bpy,os,math
import numpy as np
from mathutils import Matrix,Vector
from mathutils.bvhtree import BVHTree
from functools import lru_cache
D=bpy.data.objects
I=Matrix.Identity(4)
R=lambda a:Matrix.Rotation(a,4,'X')
Z=lambda a:Matrix.Rotation(a,4,'Z')
M=lambda x,y,z:Matrix.Translation(Vector((x,y,z)))
@lru_cache(None)
def objdata(name):
 ob=D[name]
 mesh=ob.data
 verts=np.empty((len(mesh.vertices),3),np.float32);mesh.vertices.foreach_get('co',verts.ravel())
 tris=np.empty((len(mesh.loop_triangles),3),np.int32);mesh.loop_triangles.foreach_get('vertices',tris.ravel())
 return verts,tris
def group(names,xf=I):
 for name in names.split():
  o=D[name.strip('*')]
  for sub in (o.children_recursive if name.endswith('*') else o.children):
   if sub.type=='MESH':
    v,t=objdata(sub.name)
    mat=np.asarray(xf@sub.matrix_world,dtype=np.float32)
    w=v@mat[:3,:3].T+mat[:3,3]
    yield sub.name,w,t,w.min(0),w.max(0)
def hit(A,B):
 res=set()
 for n,v,t,lo,hi in A:
  tree=None
  for q,w,f,l,h in B:
   if (hi<=l).any() or (h<=lo).any():continue
   if tree is None:tree=BVHTree.FromPolygons(v,t,all_triangles=True)
   pairs=tree.overlap(BVHTree.FromPolygons(w,f,all_triangles=True))
   if pairs:res.add(n+' / '+q)
 return res
def test(a,b,x=I,y=I):
 return hit(list(group(a,x)),list(group(b,y)))
def series(name,f,n=9):
 results={}
 for k in range(n):
  for h in f(k/(n-1)):results.setdefault(h,[]).append(k)
 for item,steps in sorted(results.items()):print(name,item,min(steps),max(steps))
def pivot(n,axis):
 p=D[n].matrix_world
 return p@axis@p.inverted()
def key(t):
 p=D['socket2'].matrix_world@M(0,0,.128)@Z(t*math.tau)
 return p@D['post0'].matrix_world.inverted()
series('key',lambda t:test('post0 cap0 end0','panel2 housing1_-1* housing1_1* dial1*',key(t)),14)
series('hinge',lambda t:test('post0 cap0 end0','hinge2* inlay2 door2',key(t),pivot('door2',R(math.pi/2+.104))),14)
series('corner',lambda t:test('return0* door0','post0* post3* canopy panel1 panel0 panel3',pivot('door0',R((math.pi/2+.104)*t))),11)
series('lift',lambda t:test('wing1*','lock moth crown',pivot('wing1',Matrix.Rotation(-1.436*t,4,'Y'))))
series('dog',lambda t:test('dog0','crown',pivot('dog0',Z(1.8*t))))
series('petal',lambda t:test('petal0*','flower chassis sill0* ankle1* petal1*',pivot('petal0',R(1.199*t))))
series('spool',lambda t:test('dial1*','panel2 housing1_-1* housing1_1*',pivot('dial1',R(t*math.pi/3))))
series('slide',lambda t:test('panel3*','chassis canopy',M(-t*.814,0,0)),4)
for a,b in [('guide*','back0*'),('petal0* petal1*','shell'),('stem*','petal0* petal1*'),('grille*','collar'),('panel3*','chassis'),('panel2*','shell'),('crown','dog0'),('canopy','shell guide*')]:
 for contact in test(a,b):print('fixed',contact)

