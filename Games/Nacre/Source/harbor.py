"""Prove clearance of the miniature for arbitrary rotations and straight-ahead passages."""
exec(open('measure.py',encoding='utf-8-sig').read().split('def limits')[0],globals())
def coords(name,relative):
 for (nm,m),(v,f) in buf.items():
  if name!=nm:continue
  mat=np.array(parts[relative].matrix_world.inverted() @ parts[name].matrix_world)
  yield m,np.array(v)@mat[:3,:3].T+mat[:3,3]
ship=np.concatenate([v for m,v in coords('junk','junk')])
shipRadius=np.linalg.norm(ship[:,:2],axis=1).max()
beam=abs(ship[:,1]).max()
print('Hull',shipRadius,beam,ship[:,2].min(),ship[:,2].max())
for j in range(8):
 nm='isle'+str(j)
 outer=0;inner=1;channel=1;top=0
 for sub in [nm,'lantern'+str(j)]:
  for m,v in coords(sub,nm):
   rad=np.linalg.norm(v[:,:2],axis=1)
   outer=max(outer,rad.max());top=max(top,v[:,2].max())
   a=v[v[:,2]>.095]
   if len(a):
    inner=min(inner,np.linalg.norm(a[:,:2],axis=1).min())
    channel=min(channel,abs(a[:,:2]).min())
 print(nm,'outer, inner, height, turning gap',np.round([outer,inner,top,inner-shipRadius],4))
 assert inner>shipRadius and outer<.855
 # restrict to the sea lanes present on each tile
 for k in range(4):
  if not [3,5,7,3,3,7,7,3][j]&(1<<k):continue
  for sub in [nm,'lantern'+str(j)]:
   for m,v in coords(sub,nm):
    a=v[(v[:,2]>.095)&(v[:,1-k%2]*(1 if k<2 else -1)>0)]
    assert not len(a) or abs(a[:,k%2]).min()>beam,(j,k,m)

