# Map of the Inland Sea | eight captive canal tables
# Beds sit between the cabinet walls with a hide-covered seam below the tables
for j in range(2):
 s=2*j-1;x=1.73*s
 group('bed'+str(j),'case')
 plate(VS,x,0,2.697,3.454,3.519,.183,.101,.017)
 plate(B,x,0,2.718,3.457,3.527,.035,.099,.009)
 plate(D,x,0,2.868,3.457,3.52,.041,.101,.011)
 plate(O,x,0,2.905,3.451,3.494,.017,.087,.006)
 contour(AU,x,0,2.928,3.405,3.468,.11,.009)
 for t in [-1,1]:
  for q in [-1,1]:
   screw(x+q*1.579,t*1.557,2.925,.041)
   sparkle(x+q*1.391,t*1.557,2.922,.071)
  for q in [-1,1]:
   v=x+1.449*q
   star(AU,v,t*.156,2.921,.09,.009,6)
  for q in [-1,1]:
   v=x+.154*q
   star(G,v,t*1.508,2.921,.109,.011,4)
 # A fold-flat bail with an enamel thumb rest in the gap between islands
 x=s*3.196
 for d in [-1,1]:cyl(D,x,d*.201,2.917,.066,.121,.009,20)
 group('bail'+str(j),'bed'+str(j),(x,0,3.035))
 line(G,[(0,-.204,0),(.159*s,-.142,0),(.178*s,-.088,0),(.178*s,.088,0),(.159*s,.142,0),(0,.204,0)],.029,10)
 plate(B,s*.153,0,-.021,.218,.269,.061,.096,.009)
 plate(Y,s*.153,0,.037,.19,.237,.034,.088,.008)
 for u in [-1,1]:dash(G,s*.131,.061*u,s*.186,0,.071,.015)
# Elevator rods and double runners have their own frames for extension
for s in [-1,1]:
 for t in [-1,1]:
  x=s*3.325;y=t*1.613
  group('piston%d_%d'%(s,t),'case',(x,y,2.524))
  cyl(B,0,0,-1.184,.074,1.311,.009,24)
  wire(G,0,0,.081,.077,.009,24)
  group('slide%d_%d'%(s,t),'case',(x,y,2.633))
  plate(B,-s*.474,0,-.026,1.339,.144,.061,.041,.009)
  plate(BP,-s*.496,0,.028,1.381,.098,.041,.039,.008)
def pagoda(x,y,z,sc,hues,tiers=2):
 # swept hip roofs, eaves and ridge studs
 def p(a,b,c):return (x+a*sc,y+b*sc,z+c*sc)
 def roof(start,width):
  def ringrow(u,h):
   pts=[]
   for i in range(4):
    for j in range(9):
     k=j/4.5-1
     a,b=radial(width*u,width*u*k,i*P)
     pts.append(p(a,b,start+h+width*u*.224*k**4))
   return pts
  rows=[ringrow(.899,-.018),ringrow(1,0),ringrow(.744,.023),ringrow(.426,.071),ringrow(.22,.109)]
  join(B,rows[:2])
  join(N,rows[1:])
  line(AU,rows[1]+[rows[1][0]],.008*sc,6)
  for j in range(4):
   line(B,[row[j*9] for row in rows[1:]],.009*sc,6)
   for k in [2,4,5,7]:
    line('blued',[row[j*9+k] for row in rows[1:]],.005*sc,5)
   pearl(G,*rows[1][j*9],.014*sc,None,8)
 plate(D,x,y,z,.344*sc,.341*sc,.067*sc,.039*sc,.006)
 for j in range(tiers):
  st=.05+.175*j
  w=.256-j*.044
  box(hues,*p(0,0,st),w*sc,w*sc,.128*sc,.004,.005)
  for u in [-1,1]:
   for v in [-1,1]:cyl(Y,*p(u*w*.496,v*w*.496,st),.019*sc,.134*sc,.003,10)
   for k in [-1,0,1]:
    box(D,*p(u*w*.5,w*k*.217,st),.011*sc,.012*sc,.127*sc,.002)
    box(D,*p(w*k*.217,u*w*.5,st),.012*sc,.011*sc,.127*sc,.002)
  for c in [.019,.091,.114]:plate(B if c>.1 else D,*p(0,0,st+c),(w+.02)*sc,(w+.02)*sc,.009*sc,.01*sc,.001,2)
  roof(st+.12,w*.784)
 end=.286+.175*(tiers-1)
 cyl(B,*p(0,0,end-.029),.017*sc,.129*sc,.003,12)
 for j in range(3):
  pearl(G,*p(0,0,end+.029*j),(.034-.006*j)*sc,.012*sc,14)
def treelet(x,y,z,r,flower=False):
 def p(a,b,c):return x+a*r,y+b*r,z+c*r
 # Bent pine limbs with tiered, irregular needle pads. Cherry has raised clusters of enamel petals.
 spine=[(0,0,0),(-.117,0,.21),(-.163,.031,.412),(-.056,.046,.585),(-.083,.002,.711),(.022,0,.977)]
 line(D,[p(*k) for k in spine],.064*r,9)
 for k in range(7):
  h=.347+.109*k;a=2.398*k
  u,v=polar(.376-.049*k,a,T)
  pt=p(u,v,h)
  line(D,[p(-.112 if k<5 else -.061,0,h-.11),p(u*.865,v*.865,h-.071),pt],.039*r,7)
  for m in range(4):
   e=a+m*1.89
   dx,dy=polar(.086 if m else 0,e,T)
   mat=(['peach','carmine','shell','peach'] if flower else ['jade','weed','fern','celadon'])[(k+m)%4]
   w=(.174-.008*k)*r
   ellipse(mat,*p(u+dx,v+dy,h+.026*m),w,w*.705,w*(.676 if flower else .399),e,9,5)
  if flower:
   for m in range(5):
    dx,dy=polar(.048,m,5)
    ellipse('shell',*p(u+dx,v+dy,h+.168),.034*r,.057*r,.022*r,-m*T/5,7,4)
   pearl(G,*p(u,v,h+.182),.029*r,.025*r,8)
  else:
   for t in range(3):
    u0,v0=polar(.093,a+.69*t,T)
    line('olive',[p(u,v,h+.094),p(u+u0,v+v0,h+.132)],.014*r,5)
def headland(x,y,z,seed):
 rng=random.Random(seed)
 points=[(x+cos(u)*r,y+sin(u)*r) for k in range(23) for u in [T*k/23] for r in [.183+rng.random()*.027]]
 for k,(m,f,h) in enumerate([(Z,1,.022),('stone',.946,.061),('weed',.861,.091),('jade',.792,.107)]):
  poly(m,[(x+(u-x)*f,y+(v-y)*f) for u,v in points],z+h*.52-.012,h*.48+.012,.005)
 for j in range(6):
  u,v=polar(.157,j+.12*seed,6)
  ellipse('stone' if j%2 else 'olive',x+u,y+v,z+.074,.046,.037,.043,j*.927,10,6)
 for k in range(4):
  a=T*(seed*.147+k*.25)
  u,v=polar(.124,a,T)
  dx,dy=polar(.038,a+P,T)
  pearl('fern',x+u,y+v,z+.108,.028,.017,8)
  pearl('jade',x+u+dx,y+v+dy,z+.105,.033,.027,8)
def beacon(x,y,z):
 # Fire boxes in lacquered lighthouse shrines
 cyl(D,x,y,z,.096,.061,.008,24)
 lathe(Y,x,y,[(.087,z+.058),(.069,z+.093),(.047,z+.158),(.064,z+.184)],24)
 cyl(B,x,y,z+.179,.098,.03,.005,24)
 cyl('fire',x,y,z+.208,.076,.127,.004,18)
 for j in range(4):
  a,b=polar(.075,j+.5,4)
  cyl(Y,x+a,y+b,z+.208,.011,.127,.002,9)
 for a in [.224,.311]:wire(G,x,y,z+a,.076,.005,21)
 for j in range(8):
  x0,y0=polar(.117,j,8)
  line(B,[(x+x0*f,y+y0*f,z+h) for f,h in [(1,.351),(.749,.37),(.39,.389),(.155,.416)]],.004,6)
 cyl(B,x,y,z+.329,.088,.019,.004,24)
 lathe(N,x,y,[(.119,z+.348),(.089,z+.368),(.046,z+.386),(.019,z+.417)],24)
 wire(G,x,y,z+.351,.115,.007,28)
 pearl('fire',x,y,z+.42,.036,.038,14)

def district(i):
 kinds=[3,5,7,3,3,7,7,3]
 angles=[2,1,3,2,0,1,2,3]
 x,y=(i%4-1.5)*1.713,(.5-i//4)*1.72
 group('isle'+str(i),'bed'+str(i%4//2),(x,y,2.922),(0,0,-angles[i]*P))
 cyl(D,0,0,-.011,.849,.031,.009,84)
 cyl(O,0,0,.019,.832,.026,.008,84)
 wire(B,0,0,.046,.812,.011,80)
 cyl('sea',0,0,.041,.763,.014,.006,88)
 for k in range(4):
  a=k*P
  x,y=polar(.614,k+.5,4)
  for j in range(3):
   bridge(TQ,0,0,.058,.486+.099*j,a+.358,a+1.213,.006,18,5)
  if (k+i)%3!=0 or (k==0 and i!=4):
   headland(x,y,.048,i*4+k)
   if k==0 and i in [0,2,3,5]:
    group('lantern'+str(i),'isle'+str(i),(x,y,.151))
    beacon(0,0,0)
    wire(G,0,0,.012,.173,.009,26)
    at('isle'+str(i))
   elif (k+i)%4==2 or (k==0 and i==1):
    pagoda(x,y,.151,.729 if k%2 else .716,'bone' if k%2 else 'peach',1+(k%2))
   else:treelet(x,y,.143,.304+.018*sin(i+4*k),(k+i)%3==2)
  else:
   ellipse('stone',x,y,.061,.124,.091,.082,.25*k,14,7)
   ellipse('celadon',x+.074,y,.074,.094,.072,.12,.571*k,12,7)
   for j in [0,1,2]:
    u,v=polar(.128,j,3);pearl('jade',x+u,y+v,.089,.039,None,10)
  if kinds[i]&(1<<k):
   # A wide luminous jade channel with gold towpaths right up to the rim
   dx,dy=polar(.486,k,4)
   box(TQ,dx,dy,.053,.318,.694,.008,.002,.021,-a)
   for s in [-1,1]:
    u,v=radial(s*.146,.178,-a);b,c=radial(s*.146,.827,-a)
    dash('strand',u,v,b,c,.063,.013,7)
   for l in range(3):
    u,v=polar(.464+.154*l,k,4)
    box(Z,u,v,.062,.141,.025,.009,.002,.01,-a)
  else:
   u,v=polar(.615,k,4)
   box(B,u,v,.058,.241,.046,.031,.007,.016,-a)
   for j in range(2):bridge(B,0,0,.061,.687+.062*j,P-a-.263,P-a+.263,.009,18)
 # Broad mooring circle, with the home and endpoint bearing distinct symbols
 cyl(O,0,0,.054,.269,.019,.005,48)
 wire(Z,0,0,.071,.243,.009,48)
 if i==4:
  shape(Y,[(-.165,-.024),(-.114,-.082),(.113,-.082),(.175,-.015)],.071,.012)
  for s in [-1,1]:
   poly(Y if s<0 else 'peach',[(s*.011,0),(s*.124,.016),(s*.022,.166)],.074,.009)
 elif i==7:
  for j in range(2):dash(Y,-.138,.054+j*.037,.138,.054+j*.037,.074,.013)
  for s in [-1,1]:dash(Y,s*.093,.104,s*.106,-.112,.074,.013)
 else:
  wire(AU,0,0,.074,.144,.008,38)
  sparkle(0,0,.075,.117,B)
 for k in range(4):
  a=P*k+.18
  bridge(G,0,0,.06,.788,a+.086,a+1.115,.009,22)
  shape(G,[polar(r,t,T) for r,t in [(.743,a+.154),(.821,a+.154),(.785,a+.017)]],.056,.014)
for j in range(8):district(j)
# Small light wells on the inner edge of the table beside the exit
at('bed1')
for j in range(4):
 x,y=1.723+(.127 if j%2 else -.127),.117 if j<2 else -.117
 cyl(B,x,y,2.922,.091,.029,.006,24)
 group('fire'+str(j),'bed1',(x,y,2.945))
 pearl('fire',0,0,.006,.065,.05,16)
 at('bed1')

