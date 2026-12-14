# Folded corner guards, lotus palmettes and etched sleeves. Keep hardware on its own rail.
def petal(m,x,y,z,dx,dy,r):
 d=hypot(dx,dy)
 u,v=-dy/d,dx/d
 path=curve((x,y),(x+dx*.24-u*r*.19,y+dy*.24-v*r*.19),(x+dx*.67+u*r*.51,y+dy*.67+v*r*.51),(x+dx,y+dy),12)
 ribbon(m,path,z,lambda t:r*(.048+sin(pi*t)**.65*(1.21-.467*t)),lambda t:r*.74*(.189+sin(pi*t)**.714),True)
def plume(x,y,z,sg,r,m=G):
 for i in range(-2,3):
  a=i*.436
  length=r*(1-.139*abs(i))
  petal(m if i%2==0 else AU,x,y,z,length*sin(a),sg*length*cos(a),.136*r)
def corner(x0,side,back):
 # Gilt collar, scallop escutcheon and enamel spandrels.
 for y0,sg in [(3.48,-1),(.793 if back else 1.256,1)]:
  def pt(x,y):return x0+x,y0+sg*y
  q=[pt(*p) for p in [(-.203,-.042),(.203,-.042),(.203,.12),(.17,.163),(.17,.289),(.116,.338),(.095,.424),(0,.546),(-.095,.424),(-.116,.338),(-.17,.289),(-.17,.163),(-.203,.12)]]
  shape(D,q,0,.052,.009)
  trace(G,q+q[:1],.05,.009,7)
  q=[pt(x*.85,y) for x,y in [(-.185,.084),(.185,.084),(.148,.254),(.113,.317),(0,.489),(-.113,.317),(-.148,.254)]]
  shape(N,q,.049,.018,.005)
  plume(*pt(0,.217),.067,sg,.201)
  pearl('red',*pt(0,.186),.085,.051,.022,14)
  wire(G,*pt(0,.186),.081,.061,.009,30)
  for k in [-1,1]:
   stud(*pt(.121*k,.123),.069,.022)
  for y,w in [(.005,.425),(.061,.404)]:
   plate(B,*pt(0,y),.011,w,.035,.061,.015,.005)
 if not back:
  plate(D,x0,.996,.005,.421,.542,.049,.091,.006)
  plate(G,x0,.986,.054,.384,.47,.018,.067,.006)
  plate(VS,x0,.999,.069,.337,.422,.016,.051,.003)
  crest(x0,.993,.091,.124,G)
  for s in [-1,1]:
   for t in [-1,1]:stud(x0+.138*s,.996+.165*t,.084,.017)
  # Single gilded sleeve at two thirds height
  for s in [-1,1]:plate(G,x0,2.318+s*.076,.004,.394,.023,.049,.011,.005)
  plate(B,x0,2.319,.001,.366,.146,.044,.063,.004)
  for k in range(-2,3):
   x=x0+k*.067
   shape(VS,[(x-.032,2.319),(x,2.373),(x+.032,2.319),(x,2.265)],.045,.009)
   pearl(NA,x,2.319,.056,.012,.008,9)
for j in range(2):
 face('cappings'+str(j),'case',pi*j,2.322,0)
 for sg in [-1,1]:corner(3.738*sg,sg,j==1)
# The gold leaf in the four recessed strap fields curls around the centre pins
for s in [-1,1]:
 for j in range(2):
  at('strap%d_%d'%(s,j))
  for k in [-1,1]:
   for q in [-1,1]:
    for i in range(5):
     x=(.284+.2*i)*k
     petal('nacre' if i%2 else AU,x,.034*q,.098,.118*k,.055*q,.015)
   line(AU,[(k*u,0,.101) for u in [.139,1.403]],.007,7)
  wire(G,0,0,.104,.088,.009,32)
  star(G,0,0,.104,.081,.011,6)
  pearl('red',0,0,.119,.033,.021,14)
  for d in [-1,1]:
   u=d*travel*.5
   for i in range(12):
    x,y=polar(.124,i,12)
    stud(x+u,y,.186,.009,AU)
# Bronze end shoes on the outer edge of each lid corner. All decoration falls within the bead.
at('lid')
for a in range(4):
 sx=1 if a in (0,3) else -1
 sy=1 if a<2 else -1
 u=3.614*sx;v=1.954*sy
 path=[(u+.275*cos(t),v+.275*sin(t)) for i in range(24) for t in [a*P-.24+(P+.48)*i/23]]
 shape(B,[ (u,v) ]+path,.639,.029,.005)
 screw(u+sx*.038,v+sy*.038,.669,.036)
 for r in [.117,.177,.241]:
  bridge(AU,u,v,.669,r,a*P-.194,(a+1)*P+.194,.009,26)
 for k in range(5):
  angle=(a+(k+.5)/5)*P
  x=u+.204*cos(angle);y=v+.204*sin(angle)
  pearl(NA,x,y,.677,.021,.013,10)
# A double ring of satin stitches and a scalloped compass in the table mat.
at('table')
for i in range(144):
 for r in [7.704,8.495]:
  a,b=polar(r,i+.117,144);c,d=polar(r,i+.727,144)
  dash('bronze',a,b,c,d,-.004,.007,5)
for i in range(8):
 a=8.111;u,v=polar(a,i,8)
 wire(B,u,v,-.004,.327,.009,38)
 for j in range(4):
  angle=T*i/8+P*j
  path=[(u+dx,v+dy) for x,y in [(0,0),(-.052,.123),(0,.286),(.052,.123)] for dx,dy in [radial(x,y,-angle)]]
  trace(AU,path+path[:1],-.003,.007,5)
 for k in range(14):
  x,y=polar(8.12,i+(k+1)/15,8)
  star(AU,x,y,-.005,.046,.005,4)

