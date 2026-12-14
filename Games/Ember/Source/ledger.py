# East: the self-counting ledger behind two doors
def prism(m,n,r,length,b=.02,face=None):
 def ringat(x,rad):
  return [(x,rad*sin(T*(k+.5)/n)*-1,rad*cos(T*(k+.5)/n)) for k in range(n)]
 join(m,[ringat(-length/2,r-b),ringat(-length/2+b,r),ringat(length/2-b,r),ringat(length/2,r-b)])
def onface(k,n,r,u,v,lift=0):
 # point on face k of an n-sided drum: u along the axle, v along the face (up when shown)
 a=T*k/n;d=r*cos(pi/n)+lift
 return (u,-sin(a)*d+cos(a)*v,cos(a)*d+sin(a)*v)
DX=lambda i:-2.04+.68*i
at('east')
box(D,0,-.1,.06,5.3,3.5,.05,.012,.1)
box('plum',0,-.1,.09,5.18,3.38,.03,.008,.08)
for x in [-2.62,2.62]:box(D,x,-.1,.45,.08,3.5,.9,.01)
for y in [1.62,-1.82]:box(D,0,y,.45,5.3,.08,.9,.01)
for x in [-2.62,2.62]:line(G,[(x,-1.85,.9),(x,1.65,.9)],.014,5)
r7=.27
for i in range(7):
 x=DX(i)
 # cradle
 for s in [-1,1]:box(B,x+s*.28,-.85,.1,.05,.36,.34,.01)
 group('drum%d'%i,'east',(x,-.85,.42))
 prism('ivory',7,r7,.5,.015)
 for k in range(7):
  for q in range(k):
   u=(q-(k-1)/2)*.075
   p=onface(k,7,r7,u,0,.0)
   # pip: a small dome sitting on the face, oriented along its normal
   a=T*k/7
   pts=[onface(k,7,r7,u+.026*cos(T*j/10),.026*sin(T*j/10),.004) for j in range(10)]
   top=onface(k,7,r7,u,0,.016)
   geom('garnet',pts+[top],[tuple(range(10))[::-1]]+[(j,(j+1)%10,10) for j in range(10)])
  if k==0:
   pts=[onface(0,7,r7,.05*cos(T*j/16),.05*sin(T*j/16),.004) for j in range(16)]
   line(G,pts+[pts[0]],.006,4)
 at('east')
 # gem column: how many drums show this drum's number
 box(D,x,.25,.1,.16,1.5,.04,.01,.05)
 for k in range(7):
  group('gem%d_%d'%(i,k),'east',(x,-.35+.2*k,.14))
  cyl(G,0,0,0,.06,.025,.006,16)
  pearl('amber',0,0,.02,.045,.03,14)
  at('east')
 # index plate
 box('soot',x,-1.42,.1,.5,.16,.03,.006,.03)
 frame(G,x,-1.42,.13,.5,.16,.008,.03)
 for q in range(i):pearl(G,x+(q-(i-1)/2)*.07,-1.42,.13,.022,.015,8)
 if i==0:
  pts=[(x+.035*cos(T*j/12),-1.42+.035*sin(T*j/12),.135) for j in range(13)]
  line(G,pts,.006,4)
# a gilt rule and wheat sheaves above the gems
line(G,[(-2.4,1.2,.12),(2.4,1.2,.12)],.012,5)
for i in range(7):
 x=DX(i)
 for k in range(5):
  a=(k-2)*.12
  line('wheat',[(x,1.0,.12),(x+sin(a)*.32,1.0+cos(a)*.32,.12)],.007,4)
  pearl('wheat',x+sin(a)*.34,1.0+cos(a)*.34,.12,.025,.02,8)
for side,hinge,sgn in [('eastL',-2.56,1),('eastR',2.56,-1)]:
 group(side,'east',(hinge,-.1,.86))
 w=2.54
 box(D,sgn*w/2,0,0,w,3.34,.09,.015,.04)
 box(N,sgn*w/2,0,.085,w-.12,3.2,.02,.005,.03)
 frame(G,sgn*w/2,0,.105,w-.14,3.18,.014,.04)
 frame(B,sgn*w/2,0,.106,w-.3,3.02,.008,.03)
 # a harvest moon over a stook of wheat
 cx=sgn*w*.52
 if sgn>0:
  cyl('ochre',cx,.7,.1,.42,.03,.01,40);ring(G,cx,.7,.13,.42,.03,.02,.005,40)
  for k in range(5):pearl('oak',cx-.2+.1*k,.62+.06*sin(k),.13,.03,.01,8)
 else:
  for k in range(9):
   a=(k-4)*.09
   line('wheat',[(cx,-.9,.11),(cx+sin(a)*.9,-.9+cos(a)*1.5,.11)],.012,4)
   for q in range(4):pearl('wheat',cx+sin(a)*(.75+.06*q),-.9+cos(a)*(1.25+.1*q),.11,.03,.02,8)
  line('rust',[(cx-.25,-.2,.12),(cx+.25,-.2,.12)],.03,6)
 for k in range(6):maple(['maple','birch','rust'][k%3],sgn*(.35+.3*k),-1.3+.25*sin(k*1.7)+(.0 if sgn>0 else .0),.11,.12,k,.012)
 for y in [-1.2,1.2]:cyl(B,0,y,-.05,.05,.12,.01,16)
 at('east')
group('latch','eastL',(2.56,0,.1))
cyl(B,0,0,0,.2,.06,.012,24);ring(G,0,0,.05,.2,.04,.03);cyl('amber',0,0,.06,.13,.03,.008,20)
shape(G,[(-.05,-.14),(.05,-.14),(.03,.14),(-.03,.14)],.09,.03,.005)
at('east')
