# Flank dials and the two pivot releases
def socket(x,y,z,r=.276):
 # Round bezel, broached square throat and recessed floor. The spindle turns with the crank.
 cyl(B,x,y,z,r,.061,.012,64)
 ring(N,x,y,z+.058,.193,.069,.042,.009,64)
 wire(G,x,y,z+.101,.173,.008,56)
 def section(rad,h,square=False):
  return [(x+a*k,y+b*k,z+h) for j in range(64) for a,b in [(cos(T*j/64),sin(T*j/64))] for k in [rad/max(abs(a),abs(b)) if square else rad]]
 join(D,[section(.139,.061),section(.139,.12),section(.132,.134),section(.083,.134,True),section(.076,.127,True),section(.076,.061,True)],True)
 join(G,[section(.127,.134),section(.085,.134,True),section(.085,.131,True),section(.127,.131)],True)
 wire(B,x,y,z+.113,.139,.006,48)
 for i in range(12):
  dx,dy=polar(.156,i,12)
  stud(x+dx,y+dy,z+.101,.011)
def dial(s):
 face('end'+str(s),'case',s*P,3.916,1.893)
 plate(N,0,.203,0,4.296,2.731,.051,.143)
 rim(B,0,.23,.045,4.308,2.717,.052,.126,.043,.009)
 contour(G,0,.23,.096,4.25,2.646,.084,.009)
 for sign in [1,-1]:
  x=s*sign*2.041
  for j in [-1,1]:screw(x,.23+j*1.237,.095,.053)
 x=-s*1.017
 cyl(D,x,0,.043,1.091,.066,.011,100)
 ring(B,x,0,.101,1.088,.115,.038,.009,108)
 wire(G,x,0,.125,1.065,.017,104)
 ticksat(x,0,.139,1.047,72,.012,.058,.011,3)
 cyl(INK,x,0,.107,.979,.034,.006,104)
 for j in range(8):
  u,v=polar(1.018,j,8)
  stud(x+u,v,.143,.026,G)
 # Star map chased into the stationary end field, behind the lifting arms.
 for j in range(21):
  u=s*(.096+1.767*abs(sin(2.497*j)));v=.681+.585*(.5+.482*cos(7.293*j))
  if j%4:sparkle(u,v,.054,.023,AU)
  else:pearl(Z,u,v,.057,.024,.011,9)
 for j in range(3):
  x0=s*(.44+.484*j)
  cloud(x0,1.232-.189*j,.058,.441,AU if j==1 else B,s)
 # Gilt bubbles each side of the pivot. The red bridge slides, pulling a sliding dog off the pawl.
 for k in range(2):
  u=(.67+1.32*k)*s
  cyl(D,u,.337,.047,.289,.184,.012,48)
  wire(G,u,.337,.204,.288,.011,52)
  ring(B,u,.337,.213,.249,.064,.061,.011,52)
 for j in range(5):
  x=s*(-1.744+.308*j)
  bird(x,1.217+.052*sin(j*1.845),.063,.103-.007*j,NA,-.21+.141*j)
 for j in range(10):
  x=s*(.272+.182*j);y=-.933
  for k in range(3):bridge(AU if k==1 else TQ,x,y,.054,.083+.057*k,.16,pi-.16,.007,14,5)
 # Covered clevis slot
 x=.67*s
 plate(D,x,-.374,.055,.23,1.179,.064,.09)
 plate(INK,x,-.374,.116,.117,1.149,.014,.058)
 for d in [-1,1]:
  dash(B,x+d*.149,-.016,x+d*.149,-.773,.064,.015)
  dash(G,x,-.642,x+d*.095,-.514,.137,.012)
 for j in range(2):
  x=s*(1.064+.34*j)
  band(B,[(x,-.639),(x-.178*s,-.23),(x+.234*s,-.17),(x+.11*s,.007)],.066,.014)
  for k in range(3):
   path=curve((x,-.544+.128*k),(x+s*.031,-.49+.128*k),(x+s*.171,-.52+.128*k),(x+s*.244,-.341+.128*k),14)
   foliage(G,path,.068,.038,.019,None)
 group('latch'+str(s),'end'+str(s),(.67*s,-.193,.14))
 plate(B,0,.099,.001,.192,.687,.056,.071,.008)
 plate(Y,0,.094,.048,.104,.52,.026,.047,.006)
 cyl(B,0,0,.059,.186,.067,.014,36)
 cyl(VS,0,0,.111,.156,.054,.009,40)
 wire(G,0,0,.157,.146,.013,40)
 star(G,0,0,.158,.104,.018,6)
 group('tab'+str(s),'latch'+str(s),(0,0,.159))
 pearl('fire',0,0,.031,.037,.026,14)
def ticksat(x,y,z,r,n,w,d,h,k):
 for i in range(n):
  l=d*(1 if i%k==0 else .48)
  u,v=polar(r-l*.5,i,n)
  box(G,x+u,y+v,z,w,l,h,0,0,-T*i/n)
for s in [-1,1]:dial(s)
# Three discs cut through a single painting at true circular joints.
for j,(r,w) in enumerate([(.302,.302),(.629,.319),(.952,.315)]):
 group('feather'+str(j),'end-1',(1.017,0,.148),(0,0,-[5,2,7][j]*T/8))
 if j==0:cyl('indigo',0,0,0,r,.031,.005,60)
 else:ring('indigo',0,0,0,r,w,.031,.005,96)
 wire(B,0,0,.032,r-.01,.008,96)
# Split a filled outline in screen space on radii using angular sections.
from mathutils.geometry import tessellate_polygon
def trim(points,nx,ny,d):
 out=[]
 if not points:return []
 a=points[-1];v=a[0]*nx+a[1]*ny-d
 for b in points:
  e=b[0]*nx+b[1]*ny-d
  if v*e<0:
   t=v/(v-e);out.append((a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
  if e>=0:out.append(b)
  v=e;a=b
 return out
def paint(mat,q,z):
 vs=[Vector((x,y,0)) for x,y in q]
 for tri in tessellate_polygon([vs]):
  coords=[q[k] for k in tri]
  minx,maxx=min(p[0] for p in coords),max(p[0] for p in coords)
  miny,maxy=min(p[1] for p in coords),max(p[1] for p in coords)
  for n in range(72):
   a=T*n/72;b=T*(n+1)/72;c=.5*(a+b)
   pts=trim(trim(coords,-sin(a),cos(a),0),sin(b),-cos(b),0)
   if len(pts)<3:continue
   for i,(lo,hi) in enumerate([(0,.296),(.314,.624),(.642,.945)]):
    pp=trim(trim(pts,cos(c),sin(c),lo),-cos(c),-sin(c),-hi)
    if len(pp)<3:continue
    at('feather'+str(i))
    if abs(sum(x*y1-x1*y for (x,y),(x1,y1) in zip(pp,pp[1:]+pp[:1])))<.000000001:continue
    shape(mat,pp,.0295,.005+.51*(z-.0295))
def stroke(m,path,w,z):
 q=[]
 for i,(x,y) in enumerate(path):
  a,b=path[max(0,i-1)];c,d=path[min(len(path)-1,i+1)]
  t=w/(hypot(c-a,d-b)+1e-8)
  q.append(((x+(d-b)*t,y+(a-c)*t),(x-(d-b)*t,y-(a-c)*t)))
 paint(m,[x for x,y in q]+[y for x,y in q[::-1]],z)
def dob(m,x,y,r,z):paint(m,[(x+cos(j*T/48)*r,y+sin(j*T/48)*r) for j in range(48)],z)
def pair(m,pts,z):paint(m,curve(*pts[:4],18)+curve(*pts[3:],18)[1:-1],z)
dob(AU,-.216,.143,.665,.033)
dob(Y,-.216,.143,.647,.039)
for j in range(5):
 w=.623-.102*j;v=-.478-.071*j
 stroke(G,curve((-w,v),(-.3,v+.173),(.1,v-.109),(w+.21,v+.053),17),.009,.045)
# Crane flying towards the sun
stroke(DP,curve((-.178,-.106),(-.414,-.154),(-.58,-.112),(-.869,-.271),23),.033,.045)
stroke(G,curve((-.178,-.106),(-.414,-.154),(-.58,-.112),(-.869,-.271),23),.009,.051)
# Wings of separate pearl quills, from arcing primaries down to the short coverts.
def quill(start,bend,tip,width,thick,mat,shaft=True):
 q=curve(start,((start[0]+bend[0])*.5,(start[1]+bend[1])*.5),bend,tip,14)
 both=[[],[]]
 for i,(x,y) in enumerate(q):
  dx=q[min(i+1,14)][0]-q[max(i-1,0)][0];dy=q[min(i+1,14)][1]-q[max(i-1,0)][1]
  t=i/14;d=width*max(0,sin(t*pi))**.65/max(.00001,hypot(dx,dy))*(.848+t*.231)
  for s in [0,1]:
   both[s].append((x+dy*d*(2*s-1),y-dx*d*(2*s-1)))
 paint(mat,both[0]+both[1][-2:0:-1],thick)
 if shaft:stroke(AU,q[2:13],width*.052,thick+.006)
for side in [-1,1]:
 for j in range(9):
  t=j/8
  a=(.342+1.184*t) if side==1 else (-1.415+1.327*t)
  x,y=.873*cos(a)*(-side),.873*sin(a)
  bend=(-.535+.309*t,.201+.257*t) if side==1 else (.039+.416*t,-.462+.377*t)
  quill((-.18+.138*t,-.019),bend,(x,y),.073,.051+.0051*j,['mica',Z,NA,NA][j%4])
 for j in range(6):
  t=j/5
  bend=(-.337+.242*t,.14+.117*t) if side==1 else (.025+.18*t,-.306+.23*t)
  tip=(-.484+.293*t,.139+.388*t) if side==1 else (.082+.439*t,-.501+.371*t)
  quill((-.235+.161*t,-.019),bend,tip,.064,.093+.004*j,Z if j%2 else NA,False)
pair(NA,[(-.589,-.041),(-.439,-.049),(-.063,.283),(.217,.054),(.15,-.251),(-.303,-.249),(-.589,-.041)],.117)
stroke(NA,curve((.103,.009),(.416,.003),(.439,.462),(.571,.469),29),.037,.119)
stroke(INK,curve((.316,.112),(.409,.194),(.467,.402),(.589,.476),23),.015,.125)
dob(INK,.316,.112,.015,.125)
dob(NA,.577,.469,.083,.132)
dob(Y,.564,.513,.043,.142)
dob(G,.607,.469,.024,.14)
dob(INK,.607,.469,.017,.148)
dob(NA,.612,.474,.005,.155)
paint(G,[(.628,.432),(.647,.487),(.847,.41)],.141)
stroke(B,[(.643,.453),(.829,.413)],.003,.15)
for i in range(3):
 stroke(AU,curve((-.477,-.094+.042*i),(-.241,-.084+.059*i),(-.079,-.184+.051*i),(.011,-.057+.03*i),22),.007,.128+.006*i)
# Permanent sunrise index inside the rim
at('end-1')
shape('fire',[(.951,1.08),(1.083,1.08),(1.017,.949)],.153,.016)

# Seven stepping stones. The red and white schools have opposed headings.
group('river','end1',(-1.017,0,.145))
cyl(O,0,0,0,.953,.031,.009,96)
for k in range(4):
 bridge(AU if k==0 else E,0,-.31,.034,.641+.046*k,.18,pi-.18,.009,46)
for s in [-1,1]:
 for j in range(3):
  a=(j+1)*.444*s;x,y=.819*sin(a),.819*cos(a)-.31
  pearl(Y if s==1 else NA,x,y,.034,.049,.019,16)
  wire(G,x,y,.041,.063,.007,20)
for i in range(7):
 x=.658*sin((i-3)*.444);y=.658*cos((i-3)*.444)-.31
 cyl(D,x,y,.034,.143,.016,.004,28)
 cyl('sea',x,y,.049,.117,.013,.004,24)
 wire(G,x,y,.054,.136,.007,26)
for j in range(3):
 for i in range(5-j):
  x=(i-(4-j)/2)*.251
  for k in range(2):bridge(TQ if k==1 else AU,x,-.562-j*.147,.034,.176-.039*k,.248,pi-.248,.006,12)
# Deep blue water under a misty range. The light lines follow the current.
wire(G,0,0,.032,.936,.009,100)
wire(B,0,0,.032,.907,.004,100)
for k in range(40):
 u,v=polar(.923,k,40)
 pearl(Z if k%5==0 else G,u,v,.033,.012 if k%5==0 else .006,.004,8)
cyl(AU,0,.686,.031,.166,.009,.003,54)
cyl(VS,0,.686,.039,.157,.005,.001,54)
for j in range(5):
 z=.618+.021*j;l=.141-j*.018
 dash(Y,-l,z,l,z,.044,.004)
for s in [-1,1]:
 q=[(.0,.514),(.176,.71),(.251,.637),(.312,.689),(.449,.571),(.491,.593),(.637,.437),(.404,.476),(.224,.522)]
 poly('indigo' if s<0 else E,[(s*x,y) for x,y in q],.036,.011,.001)
 line(AU,[(s*x,y,.047) for x,y in q[:7]],.0047,5)
 for j in range(3):
  bird(s*(.262+.105*j),.768-.05*j,.034,.048-.008*j,NA,.144*s)
 for j in range(3):
  a=.064+.069*j
  bridge('swell' if j>0 else B,.342*s,-.108,.034,a,.213,4.639,.004,26,5)
for i in range(6):
 index=i+(1 if i>=3 else 0);u=(index-3)*.444;sgn=1 if i<3 else -1
 group('swim'+str(i),'river',(.658*sin(u),.658*cos(u)-.31,.058),(0,0,-u+pi*(i//3)))
 m=Y if i<3 else NA
 cyl(B,0,0,0,.124,.041,.009,28)
 cyl(N,0,0,.038,.103,.014,.005,26)
 wire(G,0,0,.053,.101,.004,36)
 # Curved bodies, gilded fins and separate gill plates.
 def carp(t,a):
  w=.051*sin(pi*t)**.691*(.57+.87*t)
  return -.079+.181*t,.009*sin(6*t)+w*cos(a),.073+.777*w*sin(a)
 join(m,[[carp(k/24,a*T/22) for a in range(22)] for k in range(1,24)])
 for d in [-1,1]:
  for j in range(2):
   if j:
    path=curve((.036,-.006),(.038,d*.057),(-.006,d*.075),(-.033,d*.079),14)
   else:path=curve((-.046,-.005),(-.081,-.021*d),(-.089,.041*d),(-.11,.055*d),14)
   ribbon(m,path,.072,lambda u:(.016 if j else .024)*(.046+sin(pi*u)**.81),.014,False)
   line(G,[(x,y,.081+.005*sin(i*pi/14)) for i,(x,y) in enumerate(path[2:-2],2)],.0019,5)
  pearl(G,.064,d*.026-.007,.1,.013,.011,14)
  pearl(INK,.065,d*.026-.007,.107,.0085,.009,14)
  pearl(NA,.067,d*.026-.005,.115,.0026,.0018,8)
 line(G,[carp(.687,k*pi/16) for k in range(17)],.0028,6)
 for k in range(3):
  for j in range(4-k):
   x,y,z=carp(.59-k*.095,.63+(j+k*.5)*.61)
   pearl(G,x,y,z,.0038,.0026,8)
at('river')
# Handset return lever
group('reverse','river')
cyl(D,0,-.166,.04,.181,.061,.019,40)
cyl(E,0,-.166,.094,.153,.044,.009,36)
wire(G,0,-.166,.139,.141,.009,32)
bridge(NA,0,-.166,.14,.087,-1.267,pi-.339,.011,24,7)
shape(NA,[(-.116,-.159),(-.05,-.145),(-.112,-.074)],.139,.016)
# Square-drive sockets fitted to the forward spindle of each cantilever
for s in [-1,1]:
 group('drive'+str(s),'end'+str(s),(.67*s,.337,.58))
 group('shaft'+str(s),'drive'+str(s))
 socket(0,0,-.024,.226)
 group('bung'+str(s),'shaft'+str(s),(0,0,.108))
 plate(D,0,0,-.069,.145,.145,.069,.014,.006)
 plate(INK,0,0,-.006,.133,.133,.008,.014,.002)
 plate(G,0,0,.002,.108,.108,.004,.012,.001)
 star(VS,0,0,.006,.052,.003,6)

