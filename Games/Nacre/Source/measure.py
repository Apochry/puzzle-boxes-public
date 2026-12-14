src=open('study.py',encoding='utf-8-sig').read().split('src=open')[0].replace("config=sys.argv[sys.argv.index('--')+1:]","")
exec(src,globals())
bpy.context.view_layer.update()
def limits(nm,child=False):
 all=[]
 for (name,m),(v,f) in buf.items():
  if nm==name or child and name.startswith(nm):
   mat=np.array(parts[name].matrix_world)
   all.append(np.array(v)@mat[:3,:3].T+mat[:3,3])
 all=np.concatenate(all)
 print(nm,len(all),'bounds',np.round([all.min(axis=0),all.max(axis=0)],4))
for part in ('calf','calfFin-1','calfFin1','calfTail','platform','winder','loupe','isle','star0','reed17','piston1_1','bar1','bar2','junk','strut','shoe'):limits(part,True)
