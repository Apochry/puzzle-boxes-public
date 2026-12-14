src=open('measure.py',encoding='utf-8-sig').read().split('def limits')[0]
exec(src,globals())
from mathutils.bvhtree import BVHTree
obstacles={}
for name in ('singer','singerFin-1','singerTail','lid','sight'):
 if name not in parts:continue
 matrix=parts['lid'].matrix_world.inverted()@parts[name].matrix_world
 if name=='sight':matrix=around((-1.297,-2.61,.277),(P,0,0))@around((0,0,0),(0,0,P))
 verts=[];faces=[]
 for (nm,mat),(v,f) in buf.items():
  if nm!=name:continue
  n=len(verts)
  verts.extend([matrix@Vector(p) for p in v])
  faces.extend([tuple(n+i for i in tup) for tup in f])
 obstacles[name]=BVHTree.FromPolygons(verts,faces)
centre=Vector((-1.297,-2.61,.277+2.727))
# Cast to the three live settings in sight.py. Other points on the sculpture are ornamental.
for x,b in [(-1.421,.507),(-.812,.549),(.643,.428)]:
 pt=Vector(flank(x,b,-1,.057))
 pos=parts['lid'].matrix_world.inverted()@parts['singer'].matrix_world@pt
 d=centre-pos
 print('GEM',x,'local',np.round(pt,5),'pos',np.round(pos,5),round(atan2(d.x,-d.y),4),round(atan2(d.z,hypot(d.x,d.y)),4))
 for name,obs in obstacles.items():
  hit=obs.ray_cast(centre,-d.normalized())
  if hit[-1] and hit[-1]<d.length-.04:raise AssertionError(('BLOCK',name,round(hit[-1]-d.length,4)))

