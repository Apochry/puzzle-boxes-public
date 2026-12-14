src=open('measure.py',encoding='utf-8-sig').read().split('def limits')[0]
exec(src,globals())
from mathutils.bvhtree import BVHTree
from collections import Counter
cache={}
def mesh(nm):
 if nm not in cache:
  entries=[]
  for (name,m),(v,f) in buf.items():
   if nm!=name:continue
   entries.append((m,np.array(v),f))
  cache[nm]=entries
 return cache[nm]
def tree(names):
 bpy.context.view_layer.update()
 verts=[];faces=[];tags=[]
 for nm in names:
  matrix=np.array(parts[nm].matrix_world)
  for m,v,f in mesh(nm):
   start=len(verts)
   verts.extend(v@matrix[:3,:3].T+matrix[:3,3])
   faces.extend(tuple(start+i for i in q) for q in f)
   tags.extend([nm+'.'+m]*len(f))
 return BVHTree.FromPolygons(verts,faces),verts,faces,tags
def overlap(a,b,label):
 hits=a[0].overlap(b[0])
 if hits:
  k=Counter((a[-1][i],b[-1][j]) for i,j in hits)
  print(label,len(hits),k.most_common(3),np.round([a[1][a[2][i][0]] for i,j in hits[::len(hits)//4+1]],3))
 return len(hits)
def children(parent):
 return [ob.name for ob in [parts[parent],*parts[parent].children_recursive] if ob.name in parts]
sea=tree(['lid','keel'])
beds=tree(children('bed0')+children('bed1'))
overlap(sea,beds,'lid/beds')
under=tree(children('lower'))
overlap(beds,under,'decks')
overlap(under,tree(children('lift')),'inner mechanism')
overlap(tree(children('drawer')),tree(['case','facade']),'drawer rest')
overlap(tree(['sight','scope','cup0','cup1','cup2']),tree(['lid','keel','valance0']),'stowed')
# Edges of the openings and the raising frames
casewall=tree(['case'])
overlap(casewall,beds,'islands against wall')
splash=tree(children('singer'))
facade=tree(['facade']+['bar'+str(j) for j in range(8)])
for t in [0,.057,.189,.464,.692,.88,1]:
 parts['sight'].rotation_euler.z=t*P
 opt=tree(['sight','scope','cup0','cup1','cup2'])
 overlap(opt,facade,'sight/front')
 overlap(opt,splash,'sight/singer')
for i in range(7):
 parts['drawer'].location.y=-2.302-1.709*i/6
 overlap(tree(['loupe','handle','winder']),casewall,'tools in drawer')
# Bearings slide just above the four triangular handsets
for j in range(4):
 parts['star'+str(j)].rotation_euler.z=(j-1)*P
overlap(tree(['slide%d_%d'%(d,t) for d in [-1,1] for t in [-1,1]]),tree(['star'+str(j) for j in range(4)]+['lower']),'rails closed')
print('Margin tests done')

