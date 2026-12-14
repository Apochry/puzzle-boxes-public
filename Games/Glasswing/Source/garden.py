# Mechanical orchid. Every petal has its own hinge and a raised chased spine
group('flower','foot')
lathe(B,0,0,[(.928,.97),(1.027,.994),(1.047,1.021),(.991,1.045),(.808,1.073),(.667,1.122),(.564,1.206)],108)
for r,z,t in [(1.032,1.019,.017),(.946,1.043,.015),(.815,1.069,.014)]:wire(G,0,0,z,r,t,108,8)
cyl(K,0,0,1.194,.526,.112,.019,66)
for j in range(8):
 a=j*pi/4
 x,y=radial(0,-.61,a)
 at('flower')
 for s in [-1,1]:
  box(B,*radial(.187*s,-.564,a),1.096,.045,.096,.208,.014,.019,a)
 group('ankle'+str(j),'flower',(x,y,1.317),(0,P,a))
 cyl(B,0,0,-.209,.079,.418,.019,28)
 for s in [1,-1]:
  cyl(G,0,0,s*.175-.03,.092,.061,.012,28)
 # parametric fluted tepal
 group('petal'+str(j),'flower',(x,y,1.317),(0,0,a))
 outer=not j%2
 def pet(t,u,h=0):
  r=.603*(1-t)+.107*t+(.591 if outer else .513)*sin(t*pi)**.744
  r+=.026*cos(u*pi*2.6)*sin(pi*t)**.73+.017*(1-u*u)+h
  w=(.28+.139*sin(t*pi)**.55) if outer else (.267+.067*sin(t*pi))
  az=u*w
  return (sin(az)*r,.61-cos(az)*r,2.212*t-.121*u*u*sin(pi*t))
 rows=[]
 for k in range(45):
  t=k/44
  rows.append([pet(t,i/12) for i in range(-12,13)]+[pet(t,i/12,-.031) for i in range(12,-13,-1)])
 # profile travels along +x then +y, advancing upwards
 join(E if outer else 'garnet',rows)
 for u in [-1,0,1]:
  line(G,[pet(i/44,u,.009) for i in range(45)],.016 if u else .011,8)
 for s in [-1,1]:
  for k in range(4):
   path=[];mirror=[]
   for v in range(17):
    u=v/16;t=.083+.174*k+u*.29
    path.append(pet(t,s*(.04+.769*u),.012))
    mirror.append(pet(t,s*(.04+.769*u-.255*sin(pi*u)),.021))
   line(I if outer else G,path,.01,7)
   line(B if outer else I,mirror,.012,7)
   line(G,[pet(.083+.174*k+u*.29,s*(.04+.769*u-.12*sin(pi*u)),-.037) for u in [i/20 for i in range(21)]],.011,7)
  line(G,[pet(i/44,s*.817,-.033) for i in range(45)],.009,6)
 for k in range(4):
  x,y,z=pet(.18+k*.176,0,.001)
  pearl(I,x,y,z,.044,.068,20)
 x,y,z=pet(.5,0,-.012)
 group('jewel'+str(j),'petal'+str(j),(x,y,z),(P+.22,0,0))
 gem(0,0,0,.114,R if outer else J,.421,n=20)
group('bud','flower',(0,0,3.46))
ring(B,0,0,-.041,.264,.104,.093,.009,48)
cyl(B,0,0,.041,.24,.047,.013,56)
wire(G,0,0,.093,.223,.019,52)
cyl(E,0,0,.086,.204,.025,.009,48)
for s in [-1,1]:
 cyl(Q,s*.072,0,.11,.044,.008,.003,22)
 wire(G,s*.072,0,.12,.054,.009,24)
 gem(0,s*.133,.11,.03,I,.45,n=12)
at('flower')
lathe(E,0,0,[(.361,1.267),(.368,1.351),(.237,1.416),(.189,1.472),(.132,1.614),(.126,2.163)],60)
for r,z in [(.36,1.324),(.22,1.432),(.134,1.634),(.141,1.734),(.14,2.103)]:wire(G,0,0,z,r,.017,42)
group('spring','flower',(0,0,1.37))
gear(0,0,.01,.306,25)
for i in range(8):
 a=i*T/8
 group('style'+str(i),'flower',(0,0,1.364),(0,0,a))
 path=curve((0,-.17,.021),(.057,-.143,.319),(.072,-.34,.462),(0,-.512,.739),24)
 line(G,path,.019,8)
 pearl('lamp',*path[-1],.045,.078,18)
group('stem','flower',(0,0,2.149))
cyl(G,0,0,-.785,.091,.869,.011,38)
wire(D,0,0,.01,.102,.019,30)
group('slide','stem',(0,0,.04))
cyl(B,0,0,-.767,.062,.888,.011,32)
lathe(G,0,0,[(.079,.079),(.073,.126),(.169,.174),(.162,.226)],40)
group('imago','slide',(0,0,.245))
# Scale the thorax through a direct mesh transform
thorax(True)
scale=.375
for (p,m),(verts,faces) in buf.items():
 if p=='imago':
  for idx,v in enumerate(verts):verts[idx]=tuple(i*scale for i in v)
for s in [-1,1]:
 group('live'+str((s+1)//2),'imago',(s*.168*scale,0,0))
 wing(s,scale,True)

