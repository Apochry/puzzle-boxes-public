"""Ember | The Autumn Lantern. Blender lamplighter's workshop."""
import os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def run(file):
 exec(compile(open(file+'.py',encoding='utf-8-sig').read(),file+'.py','exec'),globals())
run('foundry')
art=json.load(open('round.json'))
replicas=[]
H=pi/2
X0,X1,Y0,Y1=-4.9,4.9,-3.1,3.1
AX,AY,AZ=-2.5,-.7,1.0   # inner corner of the shadow theatre and its floor
CEIL=3.95
PITCH=.46;CUBE=.4
def cellxy(i):
 r,c=divmod(i,4)
 return (AX-.28-PITCH*c,AY-.28-PITCH*r)
def copy(name,src,parent,p,rot=(0,0,0)):
 group(name,parent,p,rot);replicas.append([name,src])
def bordered(x,y,z,w,d,m=N,c=.13):
 box(D,x,y,z,w,d,.071,.018,c)
 box(m,x,y,z+.066,w-.067,d-.067,.024,.009,c)
 frame(G,x,y,z+.091,w-.076,d-.076,.019,c);frame(B,x,y,z+.092,w-.177,d-.177,.009,c*.8)
def arrow(x,y,z,r,d,m=I):
 pts=[(-.83,-.57),(0,.79),(.83,-.57),(0,-.21)]
 shape(m,[(x+r*(a*cos(d*H)+b*sin(d*H)),y+r*(-a*sin(d*H)+b*cos(d*H))) for a,b in pts],z,.025,.005)
def button(name,parent,x,y,z,r,d,mat=E):
 group(name,parent,(x,y,z))
 cyl(D,0,0,0,r,.077,.012)
 ring(G,0,0,.069,r,.033,.023)
 cyl(mat,0,0,.076,r-.034,.025)
 if d is not None:arrow(0,0,.108,r*.66,d)
def maple(m,x,y,z,r,a=0,h=.02):
 # Five-lobed maple leaf, serrated, with a short stem
 pts=[]
 lobes=[(0,1),(.62,.55),(.95,.05),(.5,-.2),(.35,-.55),(0,-.32),(-.35,-.55),(-.5,-.2),(-.95,.05),(-.62,.55)]
 for k,(u,v) in enumerate(lobes):
  pts.append((u,v))
  nu,nv=lobes[(k+1)%len(lobes)]
  if k%2==0 or k in (3,5):pts.append(((u+nu)*.42,(v+nv)*.42))
 def rot(u,v):return (x+r*(u*cos(a)-v*sin(a)),y+r*(u*sin(a)+v*cos(a)))
 shape(m,[rot(u,v) for u,v in pts],z,h,h*.3)
 line(G,[(*rot(0,-.32),z+h),(*rot(0,-.95),z+h)],r*.05,5)
 for u,v in [(0,.85),(.75,.38),(-.75,.38)]:line(G,[(*rot(0,-.2),z+h),(*rot(u*.8,v*.8),z+h)],r*.028,4)
def oakleaf(m,x,y,z,r,a=0,h=.018):
 pts=[]
 for k in range(15):
  t=k/14;w=.32*sin(pi*t)*(1+.35*sin(t*pi*7))
  pts.append((w,t*2-1))
 pts+= [(-u,v) for u,v in reversed(pts[1:-1])]
 def rot(u,v):return (x+r*(u*cos(a)-v*sin(a)),y+r*(u*sin(a)+v*cos(a)))
 shape(m,[rot(u,v) for u,v in pts],z,h,h*.3)
 line(G,[(*rot(0,-1.25),z+h),(*rot(0,.9),z+h)],r*.035,4)
def seg7(m,digit,x,y,z,w,h,t,a=0):
 # Seven bars of a numeral, as raised gold strokes
 on={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcdfg'}[digit]
 bars={'a':((-1,1),(1,1)),'b':((1,1),(1,0)),'c':((1,0),(1,-1)),'d':((-1,-1),(1,-1)),'e':((-1,0),(-1,-1)),'f':((-1,1),(-1,0)),'g':((-1,0),(1,0))}
 def p(u,v):return (x+w*.5*u*cos(a)-h*.5*v*sin(a),y+w*.5*u*sin(a)+h*.5*v*cos(a),z)
 for k in on:
  (u0,v0),(u1,v1)=bars[k];g=.18
  line(m,[p(u0+(u1-u0)*g,v0+(v1-v0)*g),p(u1-(u1-u0)*g,v1-(v1-v0)*g)],t,6)
def column(x,y,z,r,h):
 def p(d,t):return (d*r,z+t*h)
 lathe(D,x,y,[p(a,b) for a,b in [(1.2,0),(1.21,.05),(1,.08),(.89,.14),(.86,.86),(1,.92),(1.2,.96),(1.2,1)]],40)
 for i in range(12):
  a,b=polar(r*.86,i,12);cyl(C,x+a,y+b,z+.126*h,r*.093,.748*h,.012,10)
 for v in [.02,.065,.101,.14,.86,.90,.935,.98]:
  cyl(G if .09<v<.91 else B,x,y,z+h*v-.024,r*(1.28 if v<.09 or v>.91 else 1.08),.048,.012,40)
for name in ['body','town','theatre','ledger','lock','field','lantern']:
 if os.path.exists(name+'.py'):run(name)
run('pour')
