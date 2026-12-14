"""Rime | The Winter Garden. Blender instrument workshop."""
import os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def run(file):
 exec(compile(open(file+'.py',encoding='utf-8-sig').read(),file+'.py','exec'),globals())
run('foundry')
art=json.load(open('pattern.json'))
replicas=[]
H=pi/2
def copy(name,src,parent,p,rot=(0,0,0)):
 group(name,parent,p,rot);replicas.append([name,src])
def rod(m,x,y,z,r,h,n=32):
 lathe(m,x,y,[(r,z),(r,z+h)],n)
def mount(m,x,y,z,r,b=G):
 cyl(D,x,y,z,r,.045,.009,36)
 ring(b,x,y,z+.036,r*.985,r*.195,.039,.006,40)
 pearl(m,x,y,z+.065,r*.811,r*.46,24)
def beads(m,x,y,z,r,n,t,a=0):
 for i in range(n):
  u,v=polar(r,i+a,n);cyl(m,x+u,y+v,z,t,.017,.004,14)
def pips(n,x,y,z,r,m=I,rad=.043):
 if n==1:cyl(m,x,y,z,rad*1.14,.024,.005,20)
 elif n==2:
  for d in [-1,1]:cyl(m,x+d*r*.71,y,z,rad,.022,.005,18)
 elif n in [4,5]:
  for i in [-1,1]:
   for j in [-1,1]:cyl(m,x+r*i*.768,y+r*j*.768,z,rad,.022,.005,16)
  if n==5:cyl(m,x,y,z,rad,.022,.005,16)
 else:beads(m,x,y,z,r,n,rad)
def foliage(x,y,z,dx,dy,w,m=G):
 a,b=dy*.2,-dx*.2
 leaf(curve((x,y),(x+dx*.3+a,y+dy*.3+b),(x+dx*.62+a,y+dy*.62+b),(x+dx,y+dy),10),z,w,w*.43,m)
def sprig(x,y,z,u,v,k=1,mat=G):
 d=math.hypot(u,v)
 def f(t,n):return (x+u*t-v*n/d,y+v*t+u*n/d)
 line(mat,[(*f(t,.085*k*sin(pi*t)),z) for t in np.linspace(0,1,17)],.012*k)
 for i in range(5):
  t=i*.163+.039
  for j in [-1,1]:
   p=f(t,.085*k*sin(pi*t));q=f(t+.23,(.22*j+.052)*k)
   foliage(*p,z+.011,q[0]-p[0],q[1]-p[1],k*.049,mat)
 pearl(R,x+u,y+v,z,.071*k,.05*k,16)
def snow(x,y,z,r,m=I):
 for i in range(6):
  def p(d,h=0):return (x+r*(cos(T*i/6)*d+sin(T*i/6)*h),y+r*(sin(T*i/6)*d-cos(T*i/6)*h),z)
  line(m,[p(.06),p(1)],.044*r,6)
  for a in [-1,1]:
   line(m,[p(.55),p(.798,.245*a)],.038*r)
 cyl(m,x,y,z-.009,.13*r,.019,.003,16)
def bordered(x,y,z,w,d,m=N,c=.13):
 box(D,x,y,z,w,d,.071,.018,c)
 box(m,x,y,z+.066,w-.067,d-.067,.024,.009,c)
 frame(G,x,y,z+.091,w-.076,d-.076,.019,c);frame(B,x,y,z+.092,w-.177,d-.177,.009,c*.8)
def lozenge(m,x,y,z,w,d):
 shape(m,[(x-w,y),(x,y+d),(x+w,y),(x,y-d)],z,.027,.007)
def arc(m,x,y,z,r,a,b,t,n=32):
 line(m,[(x+cos(o)*r,y+sin(o)*r,z) for o in np.linspace(a,b,n)],t,7)
def column(x,y,z,r,h):
 def p(d,t):return (d*r,z+t*h)
 lathe(D,x,y,[p(a,b) for a,b in [(1.2,0),(1.21,.05),(1,.08),(.89,.14),(.86,.86),(1,.92),(1.2,.96),(1.2,1)]],40)
 for i in range(12):
  a,b=polar(r*.86,i,12);cyl(B,x+a,y+b,z+.126*h,r*.093,.748*h,.012,10)
 for v in [.02,.065,.101,.14,.86,.90,.935,.98]:
  cyl(G if .09<v<.91 else B,x,y,z+h*v-.024,r*(1.28 if v<.09 or v>.91 else 1.08),.048,.012,40)
 for i in range(5):
  a,b=polar(r*.889,i,5)
  line(G,[(x+a,y+b,z+.16*h),(x+a,y+b,z+.84*h)],.012)
def arrow(x,y,z,r,d,m=I):
 pts=[(-.83,-.57),(0,.79),(.83,-.57),(0,-.21)]
 shape(m,[(x+r*(a*cos(d*H)+b*sin(d*H)),y+r*(-a*sin(d*H)+b*cos(d*H))) for a,b in pts],z,.025,.005)
def button(name,parent,x,y,z,r,d,mat=E):
 group(name,parent,(x,y,z))
 cyl(D,0,0,0,r,.077,.012)
 ring(G,0,0,.069,r,.033,.023)
 cyl(mat,0,0,.076,r-.034,.025)
 arrow(0,0,.108,r*.66,d)
def scenery(x,y,z,w,h):
 # Champléve Alpine peaks with engraved slopes and tiny snowy firs
 for j in range(3):
  u=(j-1)*w*.25
  v=[.75,1,.61][j]*h
  a=x+u;b=z+j*.007
  shape([E,'rhodium','fir'][j],[(a-w*.238,y),(a,y+v),(a+w*.23,y)],b,.012)
  shape('shell',[(a-w*.108,y+.543*v),(a-w*.037,y+.69*v),(a+w*.018,y+.57*v),(a+w*.043,y+.73*v),(a+w*.11,y+.52*v),(a,y+v)],b+.012,.012)
  line(G,[(a-w*.237,y,b+.022),(a,y+v,b+.022),(a+w*.23,y,b+.022)],.009)
 for j in range(7):
  a=x+(j-3)*w*.128;b=h*(.186+.25*random.random())
  for k in range(3):
   r=b*(.253-.039*k);t=y+k*b*.239
   shape(N if j%2 else E,[(a-r,t),(a,t+b*.55),(a+r,t)],z+.041+k*.006,.012)
  line(G,[(a,y,z+.066),(a,y+b,z+.066)],.008)
 line(G,[(x-w*.485,y,z+.06),(x+w*.485,y,z+.06)],.016)
for name in ['body','stag','dial','desks','grilles','rail','bloom','filigree']:
 if os.path.exists(name+'.py'):run(name)
run('pour')

