# Top: two folding leaves over a harvest field that rises from the well.
# Its golden ears are scattered in depth; from one vantage they read as the wheels' code.
FIELDZ=5.3;RISE=3.2
eye_a,eye_h=art['eye']
d=Vector((-cos(eye_h)*sin(eye_a),cos(eye_h)*cos(eye_a),-sin(eye_h)))
up=Vector((-sin(eye_h)*sin(eye_a),sin(eye_h)*cos(eye_a),cos(eye_h)))
right=d.cross(up).normalized()
def inside(x,y,m=.25):
 if abs(x)>WX-m or abs(y)>WY-m:return False
 if math.hypot(x+3.0,y-1.75)<.75:return False
 return not(x<AX+m and y<AY+m)
group('field','case',(0,0,0))
# L-shaped bed of tilled loam with gilt edging
for cx,cy,w,dd in [((0),(AY+WY)/2,2*WX,WY-AY),((AX+WX)/2,(-WY+AY)/2,WX-AX,AY+WY)]:
 box(D,cx,cy,FIELDZ-.25,w-.02,dd-.02,.2,.01)
 box('loam',cx,cy,FIELDZ-.06,w-.06,dd-.06,.06,.01)
for k in range(17):
 y=-WY+.3+k*.34
 xs=[x for x in np.linspace(-WX+.15,WX-.15,40) if inside(x,y,.12)]
 if len(xs)>2:line('oak',[(x,y,FIELDZ+.01) for x in xs],.035,5)
line(G,[(-WX,AY,FIELDZ),(-WX,WY,FIELDZ),(WX,WY,FIELDZ),(WX,-WY,FIELDZ),(AX,-WY,FIELDZ),(AX,AY,FIELDZ),(-WX,AY,FIELDZ)],.025,6)
def ear(m,p0,p1,grains=7,size=.06):
 p0,p1=Vector(p0),Vector(p1)
 ax=(p1-p0)
 line('stalk',[tuple(p0),tuple(p1)],size*.25,5)
 for k in range(grains):
  t=(k+.5)/grains
  c=p0+ax*t
  side=ax.cross(Vector((0,0,1)))
  if side.length<1e-4:side=Vector((1,0,0))
  side.normalize()
  for s in [-1,1]:
   q=c+side*s*size*.45*sin(pi*(.15+.7*t))
   pearl(m,q.x,q.y,q.z-size*.35,size*.55*(.75+.25*sin(pi*t)),size*.5,8)
# Digits in the image plane through the field's heart
code=art['code']
center=Vector((.2,.3,FIELDZ+1.75))
bars={'a':((-1,1),(1,1)),'b':((1,1),(1,0)),'c':((1,0),(1,-1)),'d':((-1,-1),(1,-1)),'e':((-1,0),(-1,-1)),'f':((-1,1),(-1,0)),'g':((-1,0),(1,0))}
on={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcdfg'}
DW,DH,GAP=1.0,1.7,.55
# ears sit on rays from a design eye, so they line up in perspective, not just in plan
DIST=14.0;E=center-d*DIST
rnd=random.Random(1871)
placed=[];lastt=None
group('ears','field',(0,0,0))
for n,digit in enumerate(code):
 ox=(n-1)*(DW+GAP)
 for q in on[digit]:
  (u0,v0),(u1,v1)=bars[q];g=.1
  a=(ox+DW*.5*(u0+(u1-u0)*g),DH*.5*(v0+(v1-v0)*g))
  b=(ox+DW*.5*(u1-(u1-u0)*g),DH*.5*(v1-(v1-v0)*g))
  for tries in range(4000):
   t=rnd.uniform(-1.5,1.5)
   if lastt is not None and abs(t-lastt)<.6:continue
   P=[E+(center+right*u+up*v-E)*((DIST+t)/DIST) for u,v in (a,b)]
   if all(inside(p.x,p.y,.3) and FIELDZ+.45<p.z<FIELDZ+RISE-.05 for p in P):break
  else:raise Exception('no depth for bar')
  lastt=t
  placed.append((P[0],P[1]))
  ear('wheat',tuple(P[0]),tuple(P[1]),7,.075)
at('field')
# stalks, kinked to look grown rather than placed
for p0,p1 in placed:
 m=(p0+p1)/2
 base=(m.x+rnd.uniform(-.12,.12),m.y+rnd.uniform(-.12,.12),FIELDZ)
 line('stalk',[base,(m.x,m.y,(m.z+FIELDZ)/2+.1),(m.x,m.y,m.z-.02)],.012,4)
# chaff: decoy ears that, from the vantage, fall outside the numerals
def projected(p):
 q=p-E;k=DIST/q.dot(d);q=q*k-(center-E);return (q.dot(right),q.dot(up))
group('chaff','field',(0,0,0))
box_u=1.5*DW+GAP+.35;box_v=DH/2+.35
count=0
while count<46:
 x,y=rnd.uniform(-WX+.3,WX-.3),rnd.uniform(-WY+.3,WY-.3)
 if not inside(x,y,.3):continue
 h=rnd.uniform(.5,2.6);ang=rnd.uniform(0,T);tilt=rnd.uniform(.2,1.2)
 top=Vector((x,y,FIELDZ+h));L=rnd.uniform(.3,.6)
 dirv=Vector((cos(ang)*cos(tilt),sin(ang)*cos(tilt),sin(tilt)))
 p0,p1=top,top+dirv*L
 if p1.z>FIELDZ+RISE-.05:continue
 if any(abs(projected(p)[0])<box_u and abs(projected(p)[1])<box_v for p in [p0,p1,(p0+p1)/2]):continue
 ear('wheat',tuple(p0),tuple(p1),6,.06)
 line('stalk',[(x,y,FIELDZ),(x,y,FIELDZ+h)],.011,4)
 count+=1
at('field')
# Scarecrow, arms out, one sleeve pointing back toward the vantage
sx,sy=-3.95,-.05
pa=math.atan2(-d.y,-d.x)
line('oak',[(sx,sy,FIELDZ),(sx,sy,FIELDZ+2.3)],.04,6)
c,s_=cos(pa),sin(pa)
line('oak',[(sx-c*.7,sy-s_*.7,FIELDZ+1.75),(sx+c*.75,sy+s_*.75,FIELDZ+1.75)],.03,6)
lathe('plum',sx,sy,[(0,FIELDZ+1.0),(.3,FIELDZ+1.05),(.22,FIELDZ+1.5),(.14,FIELDZ+1.86),(0,FIELDZ+1.9)],16)
for k in [-1,1]:
 line('rust',[(sx,sy,FIELDZ+1.8),(sx+k*c*.72,sy+k*s_*.72,FIELDZ+1.76-(.1 if k<0 else -.04))],.085,8)
 for q in range(4):line('wheat',[(sx+k*c*.72,sy+k*s_*.72,FIELDZ+1.76),(sx+k*c*(.82+.03*q),sy+k*s_*(.82+.03*q),FIELDZ+1.62+.07*q)],.01,3)
pearl('paper',sx,sy,FIELDZ+2.08,.17,.2,16)
cyl('soot',sx,sy,FIELDZ+2.22,.3,.03,.01,24);cyl('soot',sx,sy,FIELDZ+2.24,.16,.22,.02,20)
for k in [-1,1]:pearl('soot',sx+k*.06*cos(pa+H)+c*.15,sy+k*.06*sin(pa+H)+s_*.15,FIELDZ+2.12,.025,None,8)
# sheaves at three corners
for x,y in [(WX-.5,WY-.5),(WX-.5,-WY+.5),(-WX+.6,WY-.5)]:
 for k in range(16):
  a=T*k/16
  line('wheat',[(x+.05*cos(a),y+.05*sin(a),FIELDZ),(x+.22*cos(a),y+.22*sin(a),FIELDZ+.7)],.013,3)
  pearl('wheat',x+.24*cos(a),y+.24*sin(a),FIELDZ+.75,.03,.06,6)
 wire('rust',x,y,FIELDZ+.32,.11,.025,16)
# Lid leaves
for side,hx,sgn in [('leafL',-4.75,1),('leafR',4.75,-1)]:
 group(side,'case',(hx,0,FIELDZ+.03))
 w=4.75
 box(W,sgn*w/2,0,0,w,5.9,.3,.03,.1)
 box(G,sgn*w/2,0,.29,w-.08,5.82,.03,.01,.1)
 box(N,sgn*w/2,0,.31,w-.24,5.66,.05,.012,.09)
 frame(G,sgn*w/2,0,.36,w-.36,5.5,.02,.1)
 frame(B,sgn*w/2,0,.365,w-.6,5.26,.01,.08)
 # big inlaid maple and a wreath of falling leaves
 maple('maple' if sgn>0 else 'birch',sgn*w*.52,0,.36,1.0,sgn*.25,.04)
 for k in range(14):
  a=T*k/14
  f=[maple,oakleaf][k%2]
  f(['rust','ochre','oak','maple'][k%4],sgn*w*.52+cos(a)*1.65,sin(a)*2.1,.36,.17,a+1.2,.015)
 # velvet lining shows when the leaf lies open
 box('velvet',sgn*w/2,0,-.02,w-.2,5.7,.03,.006)
 for k in range(9):
  star(G,sgn*(.6+.45*k),.9*sin(k*1.3),-.03,.07,.01,4,k)
 at('case')
# Lamp post on the rear rim with a swan-neck arm
px,py=-4.45,3.18
lathe(D,px,py,[(.3,5.24),(.3,5.34),(.22,5.42),(.2,5.6),(.14,5.7),(.12,8.3),(.18,8.42),(.12,8.5),(0,8.6)],32)
for z,r in [(5.36,.31),(5.62,.21),(5.9,.15),(8.36,.19)]:wire(G,px,py,z,r,.022,32)
for k in range(8):
 a,b=polar(.12,k,8);line(C,[(px+a,py+b,5.9),(px+a,py+b,8.25)],.012,4)
pearl(G,px,py,8.62,.08,.1,16)
hook=(-3.0,1.75,8.35)
neck=curve((px,py,8.2),(px+.25,py-.1,8.75),(hook[0]-.2,hook[1]+.1,8.75),(hook[0],hook[1],8.45),20)
line(K,neck,.05,8)
line(G,curve((px,py,7.7),(px+.5,py-.25,7.6),(px+.9,py-.6,8.3),(hook[0]+.6,hook[1]+.5,8.62),14),.02,5)
group('hook0','case',hook)
at('case')
