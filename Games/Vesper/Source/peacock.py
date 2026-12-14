# The train. Each quill is rolled over a buck and enamelled on both faces.
face('bird','lid',0,0,.478)
group('train','bird',(0,.583,-.713))
def plume(short=False):
 length=2.969 if short else 4.548
 breadth=.213 if short else .298
 profile=[(0,.019),(.24,.264),(.41,.446),(.64,.679),(.712,.821),(.81,1),(.882,.939),(.927,.755),(.978,.357),(1,.013)]
 def p(t,u,d=0):
  w=breadth*spline(profile,t)[0]
  return (w*u,t*length,-.148*t*t+w*(.168*(1-u*u)+.047*(1-abs(u)))+d)
 def layer(m,t0,t1,u0,u1,depth,sz=32,q=6,rev=False):
  pts=[[p(t,u0+(u1-u0)*k/q,depth) for k in range(q+1)] for i in range(sz+1) for t in [t0+(t1-t0)*i/sz]]
  geom(m,[a for row in pts for a in row],[(i*(q+1)+k,i*(q+1)+k+1,(i+1)*(q+1)+k+1,(i+1)*(q+1)+k)[::(-1 if rev else 1)] for i in range(sz) for k in range(q)])
 layer(LA if short else E,0,1,-1,1,0,58,10)
 layer(UL if short else MA,0,1,-1,1,-.061,46,8,True)
 for side in sides:
  pts=[p(j/57,side,-.028) for j in range(58)]
  line(B,pts,.037 if not short else .032,9)
  line(G,[p(j/56,side,.003) for j in range(57)],.013,6)
  line(GT,[p(j/47,side,-.058) for j in range(48)],.011,6)
  layer(UL if not short else MA,.22,.954,*sorted((side*.818,side*.966)),.004,42,3)
  line(GT,[p(.25+.71*j/40,side*.8,.006) for j in range(41)],.007,6)
  # Striated barbs, alternating turquoise and dark green ground
  for j in range(20):
   t=.189+j*.0244
   vs=[p(t+.045*k/5+.018*(k/5)**2,side*(.071+.698*k/5),.009) for k in range(6)]
   line(([BL,LA,'nacre'] if short else [VI,MI,MA,VI,G])[j%(3 if short else 5)],vs,.008 if j%3 else .011,6)
  for j in range(10):
   t=.247+j*.046
   line(AT,[p(t+.055*k/5,side*k/5*.874,-.064) for k in range(6)],.008,5)
 for u,z1 in [(0,.015),(0,-.076)]:
  line(G,[p(.784*j/28,u,z1) for j in range(29)],.019,7)
 for n in range(4):
  a=p(.51+n*.052,0,.028)
  pearl(G,*a,.038 if n==3 else .024,n=12)
 # laminated eyes, curved tips, an inset faceted cabochon
 def eye(m,r,d,y=-.008,back=False):
  def pt(a,c):
   u=sin(a)
   return p(.833+y+r*(.105*u+.024*u**4)*c,r*cos(a)*(.94-.195*u)*c,(-.063-d if back else d)-.013*c*c*(-1 if back else 1))
  rows=[[pt(j*T/44,c) for j in range(44)] for c in [1,.98,.84,.66,.43,.2,.023]]
  join(m,rows[::-1] if back else rows,False,False)
  line(G if not back else B,[pt(j*T/44,.988) for j in range(45)],.009 if r<.8 else .014,6)
 eye(B,1,.027);eye(VI if not short else CA,.902,.045);eye('mint' if not short else SA,.785,.057);eye(LA if not short else MD,.654,.071,-.013)
 eye(UL if not short else AB,.516,.085,-.015);eye(MA if not short else LA,.914,.027,-.008,True)
 eye(B,.625,.047,-.014,True)
 x,y,z=p(.806,0,.097)
 gem(x,y,z,.344*breadth,LA if not short else 'garnet',.572,G,26)
 if not short:
  pearl(ON,x,y-.009,z+.168*breadth,.227*breadth,.078*breadth,30)
  # Tiny polished sapphire lunette set inside the fan eye.
  line(MI,[(x+.21*breadth*sin(a),y+.275*breadth*cos(a),z+.212*breadth) for a in [-1.2+k*.1 for k in range(25)]],.005,6)
 pearl('cream',x-.023,y+.026,z+.239*breadth,.012,.008,10)
 for j in range(6):
  a=(j-2.5)*.37
  pearl(G,*p(.841+.082*cos(a),.61*sin(a),.078),.014,n=9)
 stud(*p(.977,0,.013),.028,G)
 diamond(GT,0,.815*length,p(.82,0,-.151)[2],.19*breadth,.055*length,.047)
for j in range(-9,10):
 name='quill'+str(j);a=-j*.1465
 if j==-9:
  group(name,'train',(0,0,0),(0,0,a));plume()
 else:repeat(name,'quill-9','train',(0,0,0),(0,0,a))
for j in range(-8,8):
 name='covert'+str(j);a=-(j+.5)*.165
 if j==-8:
  group(name,'train',(0,0,.215),(0,0,a));plume(True)
 else:repeat(name,'covert-8','train',(0,0,.215),(0,0,a))
# Hub carries the train and inner sun disc
at('train')
for m,r,z,h in [(D,.549,-.18,.57),(G,.572,.353,.064),(UL,.529,.417,.049)]:
 cyl(m,0,0,z,r,h,.013,68)
wire(G,0,0,.464,.49,.017)
for d in sides:
 post(d*.37,-.19,-.078,.119,.524,LA)
group('aureole','train',(0,1.984,.354))
cyl(D,0,0,-.098,1.453,.093,.023,128)
cyl(G,0,0,-.009,1.422,.052,.018,128)
cyl(SA,0,0,.027,1.363,.039,.007,128)
cyl(TO,0,0,.054,1.181,.03,.008,128)
for i in range(72):
 a=T*i/72
 shape(FL if i%2 else GT,[(u,v) for x,y in [(-.042,1.17),(0,1.351),(.042,1.17),(0,1.07)] for u,v in [radial(x,y,a)]],.078,.012)
wire(G,0,0,.094,1.182,.022,102)
wire(G,0,0,.054,1.393,.019,128)
gems(I,0,0,.059,1.398,72,.022)
# The kingfisher-blue enamel sculpture, from the instep to the poll.
# Transverse sections record the front and back of the profile instead of
# adding a separate sphere for the head. Local y is up, z faces the player.
coloradd('sapphire','0a367e',.44,.198)
coloradd('cobalt','1553ae',.442,.241)
coloradd('kingfisher','007591',.455,.219)
coloradd('betel','004554',.47,.206)
coloradd('plumage','141d56',.49,.22)
coloradd('aquafoil','33cabe',.54,.197)
SP='sapphire';CO='cobalt';KF='kingfisher';BT='betel';PL='plumage';AF='aquafoil'
group('sunbird','bird',(0,0,.563))
sections=[
 (.638,-.015,.015,-.093,.021),(.675,-.156,.156,-.079,.125),
 (.756,-.312,.311,-.063,.244),(.917,-.466,.465,-.039,.363),
 (1.148,-.558,.557,.009,.477),(1.402,-.596,.596,.065,.515),
 (1.615,-.572,.573,.081,.489),(1.804,-.492,.517,.099,.432),
 (2.019,-.333,.413,.115,.354),(2.214,-.211,.331,.131,.27),
 (2.456,-.139,.277,.145,.217),(2.652,-.144,.227,.162,.189),
 (2.831,-.202,.135,.181,.177),(2.992,-.296,.015,.21,.184),
 (3.091,-.386,-.052,.232,.191),(3.144,-.459,-.078,.246,.204),
 (3.183,-.571,-.095,.255,.216),(3.247,-.687,-.099,.261,.235),
 (3.324,-.756,-.103,.272,.247),(3.413,-.751,-.124,.28,.239),
 (3.512,-.686,-.193,.283,.21),(3.591,-.571,-.289,.277,.15),
 (3.628,-.454,-.392,.273,.041),(3.63,-.428,-.42,.271,.005)]
from functools import lru_cache
@lru_cache(maxsize=None)
def hull(y):
 l,r,z,h=spline(sections,y)
 return (r+l)/2,(r-l)/2,z,h
def skin(y,a,lift=0):
 x,w,z,h=hull(y)
 return (x+(w+lift)*sin(a),y,z+(h+lift)*cos(a))
def cheek(x,y,side=1,lift=0):
 c,w,z,h=hull(y)
 return (x,y,z+side*(h*sqrt(max(.001,1-((x-c)/w)**2))+lift))
levels=sorted(set([.638+(3.63-.638)*i/190 for i in range(191)]+[r[0] for r in sections]))
join(SP,[[skin(y,j*T/96) for j in range(96)] for y in levels])
def shell(m,grid):
 u=len(grid[0])
 geom(m,[p for row in grid for p in row],[(i*u+k,i*u+k+1,(i+1)*u+k+1,(i+1)*u+k) for i in range(len(grid)-1) for k in range(u-1)])
def barb(y,a,h,w,mat,bright=False,throat=False):
 def pt(t,c,l=0):
  flare=(.035+sin(pi*t)**.61*(1.343-.7*t))
  v=y+h*(t+.102*abs(c)**2*(1-t))
  yaw=a+.076*t*sin(a)
  height=.003+(.019 if throat else .029)*(1-t)**1.24+.009*(1-c*c)*sin(pi*t)
  return skin(v,yaw+w*c*flare,height+l)
 grid=[[pt(t/12,j/4) for j in range(-4,5)] for t in range(13)]
 shell(mat,grid)
 line(GT if bright else KF if throat else BT,[pt(t/12,-1) for t in range(6,-1,-1)]+[pt(t/12,1) for t in range(1,7)],.0036 if throat else .005,5)
 if bright or not throat:
  line(AF if bright else CO,[pt(t/12,0,.002) for t in range(1,9)],.0036,5)
for j in range(11):
 y=.715+j*.113
 for i in range(-9,10):
  val=[BT,MA,E,VI,KF,KF,SP,CO,LA,SP,SP][j]
  barb(y,(i+.5*(j%2))*T/24,.233,.148,val,j in (3,7) and i%2==0)
for j in range(12):
 y=1.951+j*.087
 for i in range(17):
  a=(i+.5*(j%2))*T/17
  val=[SP,CO,LA,SP][(i+2*j)%4] if sin(a)<.55 else [BT,KF,SP][(i+j)%3]
  barb(y,a,.185,.209,val,False,True)
# Long arcs of cloisonne set into the nape, all following the same surface.
for j in range(6):
 a=1.035+.293*j
 p=[skin(2.04+1.138*t,a+.262*sin(pi*t),.031-.019*t) for t in [k/40 for k in range(41)]]
 line(GT if j in [1,4] else AF,p,.005 if j in (1,4) else .004,6)
# Two swept cheek patches and a narrow dark eye-stripe.
def faceInlay(m,upper,lower,thick):
 top=curve(*upper,42);base=curve(*lower,42)
 grid=[]
 for j in range(8):
  t=j/7
  grid.append([cheek(x+(u-x)*t,y+(v-y)*t,1,thick+.003*sin(pi*t)) for (x,y),(u,v) in zip(base,top)])
 shell(m,grid)
group('cheeks','sunbird')
faceInlay('cream',[(-.738,3.399),(-.586,3.517),(-.482,3.631),(-.233,3.484)],[(-.738,3.398),(-.505,3.469),(-.551,3.54),(-.233,3.483)],.009)
faceInlay('nacre',[(-.708,3.343),(-.47,3.385),(-.485,3.31),(-.168,3.409)],[(-.708,3.342),(-.512,3.2),(-.339,3.262),(-.168,3.408)],.011)
faceInlay(ON,[(-.73,3.38),(-.525,3.533),(-.499,3.403),(-.16,3.463)],[(-.73,3.379),(-.513,3.372),(-.501,3.296),(-.16,3.462)],.017)
for outline in [[(-.703,3.338),(-.51,3.196),(-.339,3.258),(-.168,3.405)],[(-.719,3.408),(-.578,3.529),(-.482,3.635),(-.233,3.486)]]:
 line(G,[cheek(x,y,1,.015) for x,y in curve(*outline,32)],.0062,7)
for i in range(3):
 line(KF,[cheek(x,y,1,.014) for x,y in curve((-.41,3.231-i*.023),(-.297,3.245-i*.031),(-.227,3.256-i*.033),(-.163,3.321-i*.037),20)],.005,6)
# The eye and its setting sit tangent to the head.
x,y=-.537,3.424
pt=Vector(cheek(x,y,1,.022))
a=(Vector(cheek(x+.002,y))-Vector(cheek(x-.002,y))).normalized()
b=(Vector(cheek(x,y+.002))-Vector(cheek(x,y-.002))).normalized()
c=a.cross(b).normalized()
b=c.cross(a)
group('iris','sunbird')
ellipse(ON,0,0,0,.093,.069,.027,.055,42,20)
for r,h,t,m in [(.059,.021,.0065,G),(.05,.024,.0037,SA)]:
 wire(m,0,0,h,r,t,54,8)
pearl('honey',0,0,.021,.053,.017,40)
pearl(ON,-.005,.001,.029,.042,.022,42)
pearl('cream',-.019,.017,.051,.011,.005,20)
pearl(I,.019,-.018,.047,.004,.002,12)
localize('iris',Matrix.Translation(pt)@Matrix((a,b,c)).transposed().to_4x4())
group('cheekFar','sunbird')
for (k,m),(v,f) in list(buf.items()):
 if k in ('cheeks','iris'):
  geom(m,[(x,y,2*hull(y)[2]-z) for x,y,z in v],[tuple(reversed(a)) for a in f])
# Bill: upper and lower plates share a clean, dark parting line.
at('sunbird')
def mandible(mat,upper):
 controls=[(-1.074,3.225,.006,.001,.008),(-1.032,3.255,.042,.012,.025),(-.942,3.288,.065,.026,.067),(-.829,3.318,.077,.042,.102),(-.735,3.353,.083,.058,.124),(-.643,3.367,.082,.059,.138)]
 paths=[]
 for j in range(53):
  x=-1.074+.431*j/52
  y,r,s,w=spline(controls,x)
  def edge(t):
   return (x,y+(.003+r*sin(t) if upper else -.003-s*sin(t)),.276+w*cos(t))
  pts=[edge(T*i/48) for i in range(25)]
  paths.append(pts[::-1] if upper else pts)
 join(mat,paths)
mandible(G,True);mandible(B,False)
for d in sides:
 p=[(-1.073,3.226,.276+d*.008),(-.949,3.306,.276+d*.089),(-.846,3.294,.276+d*.09),(-.712,3.364,.276+d*.13)]
 line(AB,curve(*p,32),.0043,7)
 ellipse(D,-.782,3.375,.276+d*.106,.032,.011,.008,.39,23,10)

# A narrow plume of stalks fans out behind the crown.
def pennon(points,width,m,border=G,s=.036,detail=False):
 path=curve(*points,28);rows=[];l=[];r=[];mid=[]
 for j,u in enumerate(path):
  t=j/28
  pt=Vector(u);tang=(Vector(path[min(28,j+1)])-Vector(path[max(j-1,0)])).normalized()
  side=Vector((0,0,1)).cross(tang).normalized();normal=tang.cross(side)
  w=.018+sin(pi*t)**.63*(1.17-.44*t)
  def tip(a,b):return tuple(pt+side*width*w*a+normal*(b+.274*(1-abs(a)))*s*w)
  rows.append([tip(cos(T*i/18),sin(T*i/18)) for i in range(18)])
  l.append(tip(-1,0));r.append(tip(1,0));mid.append(tip(0,1))
 join(m,rows)
 line(border,l+r[-2::-1],min(.009,width*.092),6)
 line(G if detail else GT,mid[1:-2],.005 if width>.07 else .003,6)
 if detail:
  for edge in [l,r]:
   for i in range(5,22,3):
    a=Vector(mid[i]);b=Vector(edge[i+4])
    line(AF if m in [MA,BT,E] else KF,curve(a,a.lerp(Vector(mid[i+3]),.663),a.lerp(b,.861)+Vector((0,0,.014)),b,6),.0039,5)
for i in range(7):
 t=i/6
 x=-.451+.197*t
 tip=(-.429+.778*t,3.986-.169*t*t+.053*sin(t*pi),.3-.091*t)
 base=(x,3.529,.268)
 line(G,curve(base,(x+.029,3.768,.287),(tip[0]-.185*t,tip[1]-.124,tip[2]),tip,25),.009,7)
 u=Vector((sin(-.11+1.19*t),cos(-.11+1.19*t),0));v=Vector(tip)
 pennon([v+u*f for f in (-.116,-.054,.023,.132)],.064,VI if i%2 else KF,G,.022)
 pearl(LA,*tuple(v+Vector((0,0,.024))),.038,.011,19)
 pearl(AF,*tuple(v+Vector((0,.008,.035))),.014,.004,13)
# Gilded shanks and individually jointed toes gripping the stepped dais.
for d in sides:
 at('sunbird')
 offset=.053*d
 q=curve((d*.215,.948,-.009+offset),(d*.246,.849,-.07+offset),(d*.224,.619,-.097+offset),(d*.22,.494,.06+offset),24)
 line(B,q,.051,14)
 for i in range(6,25,3):
  pearl(G,*q[i],.058,.032,19)
 pearl(B,*q[-1],.067,.061,22)
 for j in range(-1,2):
  toes=curve(q[-1],(d*.22,.469,.144+offset),(d*.22+j*.129,.429,.251+offset),(d*.22+j*.161,.428,.379-.09*abs(j)+offset),16)
  line(G,toes,.029,10)
  for i in [4,8,12]:pearl(B,*toes[i],.032,n=13)
  x,y,z=toes[-1]
  pennon([(x,y,z-.025),(x+j*.012,y+.017,z+.012),(x+j*.029,.422,z+.052),(x+j*.035,.405,z+.078)],.021,I,B,.02)
 line(B,curve(q[-1],(d*.218,.445,-.012+offset),(d*.302,.434,-.198+offset),(d*.304,.423,-.228+offset),14),.027,10)
# Plumes on the wing are set at oblique angles like overlapping tiles.
# Both shoulders turn on ruby-capped pivots. The long primaries nest underneath.
for d in sides:
 k='wing'+str(d)
 group(k,'sunbird',(d*.457,1.858,.349),(.442,d*.092,-d*.217))
 def winglet(ctrl,w,m,trim=G,s=.043,details=False):
  pennon([(x*d,y,z) for x,y,z in ctrl],w,m,trim,s,details)
 # Enamelled upper arm, curved in to meet the flank.
 winglet([(-.076,.014,-.092),(.305,.088,-.151),(.393,-.388,-.183),(.34,-.964,-.149)],.205,BT,B,.119)
 for i in range(6):
  t=i/5
  winglet([(.113,-.111,-.08),(.521-.352*t,-.178,.084+.106*t),(.412-.167*t,-.834,.076+.08*t),(.41-.277*t,-1.199+.506*t*t,.034+.227*t)],.104,[PL,SP,CO,KF,BT,MA][i],G,.037,True)
 for i in range(5):
  t=i/4
  winglet([(.073,.014,-.002),(.456-.365*t,-.022,.082+.19*t),(.49-.363*t,-.401,.102+.194*t),(.354-.299*t,-.894+.385*t,.159+.161*t)],.122,[MA,VI,KF,SP,KF][i],G,.047,True)
 for j in range(4):
  t=j/3
  winglet([(-.062,.066,.034),(.206,.208,.054+.093*t),(.463-.39*t,-.067,.154+.082*t),(.322-.356*t,-.538+.17*t,.213+.062*t)],.113,[BT,KF,VI,E][j],G,.043)
 # A sweep of gold over the carpal joint.
 winglet([(-.079,.078,.093),(.181,.296,.179),(.506,-.006,.113),(.46,-.492,.074)],.064,GT,G,.026)
 # The pins stay on the body as the enamel vanes pass behind their bezels.
 group('clasp'+str(d),'sunbird',(.433*d,1.858,.661))
 cyl(D,0,0,-.435,.067,.438,.012,36)
 cyl(B,0,0,-.031,.13,.052,.01,40)
 wire(G,0,0,.012,.118,.011,46,9)
 wire(GT,0,0,.022,.091,.008,45)
 gem(0,0,.024,.085,MD,.767,G,32)
 for i in range(12):
  x,y=polar(.106,i,12)
  pearl(I,x,y,.024,.011,n=10)
at('sunbird')
# A fine V of gold and seed pearls follows the breast instead of encircling the neck.
for d in sides:
 def jewelcurve(t,off):
  return skin(1.421+.419*(t**.69)+off,d*(.15+.88*t),.049)
 for dz in [0,.051]:
  line(G,[jewelcurve(i/28,dz) for i in range(29)],.012,8)
 for i in range(9):
  pearl('cream',*jewelcurve(.11+.067*i,.026),.019,n=12)


# Pose the head above the keel. A small arc through the vertebrae keeps the
# enamel and settings aligned with the crown as it inclines over the breast.
for (name,metal),(verts,faces) in buf.items():
 if name not in ['sunbird','cheekFar','cheeks','iris']:continue
 for k,(x,y,z) in enumerate(verts):
  if y<=2.057:continue
  q=min(1,(y-2.057)/1.079)
  x+=.059*max(0,min(1,(-x-.714)/.36))
  verts[k]=(x+.159*q*q*(3-2*q),y-.047*q*q,z)
# The engine-turned spokes are inlaid in an illuminated
# amber plate. The spokes curve gently towards the perimeter.
at('aureole')
for j in range(60):
 a=j*T/60
 for d in [0,1]:
  p=[]
  for i in range(17):
   t=i/16
   r=1.157-.181*t-.103*d*t
   b=a-.018*t-.023*d*t*t
   p.append((r*cos(b),r*sin(b),.087))
  line('saffron' if d else 'flame',p,.0032 if d else .0044,5)
for (name,metal),(v,f) in buf.items():
 if name=='aureole':
  for j,(x,y,z) in enumerate(v):v[j]=(x*1.094,y*1.094,z)

