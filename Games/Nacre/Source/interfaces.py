"""Sample fit at the rear, drives, counterweights and at the top and bottom of the lift."""
exec(open('margins.py',encoding='utf-8-sig').read().split('sea=tree')[0],globals())
for s in [-1,1]:
 key=str(s)
 parts['bung'+key].location.z=.037
 win=parts['winder']
 win.parent=parts['drive'+key]
 win.location=(0,0,.201)
 for a in [0,1.167,3.142,4.718]:
  win.rotation_euler=(0,0,a)
  parts['shaft'+key].rotation_euler.z=a
  overlap(tree(children('winder')),tree(children('shaft'+key)+children('link'+key+'_0')),'handle')
walls=tree(['rear']+['block'+str(i) for i in range(10)])
for i in range(2):
 for t in [0,.5,1]:
  parts['screen'+str(i)].location.x=(i*2-1)*(1.746+2.046*t)
  overlap(tree(children('screen'+str(i))),walls,'rear')
for i in range(1,7):
 a=parts['bar'+str(i)]
 parts['junk'].location.x=.814*(i-3.5)
 for j in range(4):
  a.location.y=-.255+j*.195
  parts['junk'].location.z=2.479+a.location.y
  overlap(tree(['junk']),tree(['facade']),'junk/backing')
for k in [0,1]:
 # A hood over the hidden calf
 parts['platform'].location.z=.257+k*2.846
 overlap(tree(children('platform')),tree(['lower']+(['reed'+str(i) for i in range(18)] if not k else [])),'platform')
print('Interfaces checked')

# Wave plates, perimeter liners and the calf's swept volume
walls=tree(['lining'+str(i) for i in range(4)])
for level in [0,.4,.8,1.21]:
 for i in [0,1]:
  parts['bed'+str(i)].location.z=level
 overlap(walls,tree(children('bed0')+children('bed1')),'linings')
for q in range(12):
 a=T*q/12
 parts['calf'].rotation_euler.y=.057+.048*sin(a)
 parts['calfTail'].rotation_euler.y=.064*sin(a+.36)
 for d in [-1,1]:parts['calfFin'+str(d)].rotation_euler.x=d*(.176-.113*sin(a-.31))
 overlap(tree(['platform']),tree(['calfFin-1','calfFin1','calfTail']),'moving stage')

