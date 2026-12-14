# The linked shuttle tables on either side of the hinge.
def grid(i,n,h,d,dy=None,x=0):
 return (x+(i%n-(n-1)*.5)*d,((h-1)*.5-i//n)*(dy or d))
def rosepad(key,parent,x,y,z,flip=False):
 at(parent)
 cyl(D,x,y,z,.863,.048)
 cyl(N,x,y,z+.043,.809,.019)
 wire(G,x,y,z+.06,.824,.026)
 ticks(B,x,y,z+.069,.776,48,.021,.095,.013,4)
 for i in range(4):
  a,b=polar(.563,i,4)
  button(key+str(i),parent,x+a,y+b,z+.071,.241,i)
 group(key+'home',parent,(x,y,z+.065))
 cyl(B,0,0,.01,.221,.074)
 cyl(R,0,0,.081,.196,.029)
 arc(I,0,0,.12,.096,-1.22,3.047,.015)
 arrow(.098,-.01,.12,.061,0)
for k,par in enumerate(['north','desk0']):
 at(par)
 m=['amber','ice'][k]
 x0=-.866
 z=.096
 def xy(i):return grid(i,7,4,.854,.839,x0)
 bordered(x0,0,z,6.067,3.572,E if not k else N)
 for i,j in art['mazes'][k]:
  x,y=xy(i);u,v=xy(j)
  for q,r,t in [(D,.112,.182),('black',.083,.192),('foil',.012,.208)]:
   box(q,(x+u)/2,(y+v)/2,t,abs(u-x)+r*2,abs(v-y)+r*2,.011,0)
 for i in range(28):
  x,y=xy(i)
  cyl('black',x,y,.199,.143,.018,.004,24)
  wire(B,x,y,.22,.125,.011,24)
  cyl(D,x,y,.211,.053,.016,.003,18)
 for j in [1,2]:
  x,y=xy(art['ports'][j][k]);group('haven%d%d'%(k,j),par,(x,y,.216))
  ring(B,0,0,0,.259,.062,.024)
  if j==1:snow(0,0,.266-.215,.193,'snow')
  else:crest(1,0,0,.034,.19)
  for n in [-1,1]:
   lozenge(G,n*.295,0,.011,.044,.067)
 at(par)
 for i in range(6):
  for j in range(3):
   x=x0+(i-2.5)*.854;y=(j-1)*.839
   star(B,x,y,.194,.081,.012)
 rosepad('go' if not k else 'echo',par,3.071,0,.092)
 at(par)
 for j in [-1,1]:
  sprig(2.256,1.61*j,.114,1.506,0,.766)
  # Inlaid pairs of opposing arrows show how the differential works.
  arrow(3.062,j*1.177,.133,.161,1 if not k else 3,m)
 x,y=xy(art['ports'][0][k])
 group('pawn'+str(k),par,(x,y,0))
 cyl(D,0,0,.216,.19,.074)
 wire(G,0,0,.292,.169,.019,30)
 pearl(m,0,0,.289,.151,.113,24)
 star('shell',0,0,.4,.093,.011)
# Northern observatory, tall stands of one to four tiers
at('west')
bordered(0,0,.067,3.272,2.982,'fir')
for i in range(16):
 x,y=grid(i,4,4,.763,.689)
 at('west')
 box(D,x,y,.157,.707,.647,.029,.014,.07)
 box(N,x,y,.184,.672,.612,.019,.008,.042)
 group('grove'+str(i),'west',(x,y,.206))
 for j in range(4):
  group('tier%d_%d'%(i,j),'grove'+str(i),(0,-.2+j*.112,0))
  r=.233-.038*j
  shape(G,[(-r,0),(0,.158),(r,0)],.022*j,.026,.009)
  shape(['celadon','jade','swell','snow'][j],[(-r*.74,.018),(0,.124),(r*.74,.018)],.022*j+.024,.015,.004)
 at('grove'+str(i))
 box(G,0,-.219,0,.053,.098,.022)
for i,n in enumerate(art['sights']):
 if not n:continue
 d=1 if (i//4)%2 else -1
 if i<8:x,y=d*1.915,(1.5-i%4)*.689
 else:x,y=(i%4-1.5)*.763,-d*1.694
 group('eye'+str(i),'west',(x,y,.103))
 medallion(0,0,0,.183,'garnet')
 roman(n,0,0,.089,.135)
 a=3 if d==1 else 1
 if i>=8:a=0 if d==1 else 2
 u,v=polar(.227,a,4);arrow(u,v,.059,.061,a,G)
for d in [-1,1]:
 at('west')
 sprig(d*2.327,-1.409,.095,0,2.844,.636)
 for v in [-1,1]:mount('amber',d*2.155,1.666*v,.088,.113)
# The frozen lake with raised obstacles
at('east')
bordered(-.475,0,.073,4.046,3.486,'ocean')
icecols=['ice','rose','amber']
for i in range(30):
 x,y=grid(i,6,5,.632,.637,-.475)
 at('east')
 box('sea',x,y,.164,.616,.619,.023,.009,.032)
 star('swell',x,y,.187,.089,.008)
 if i in art['rock']:
  box(D,x,y,.186,.603,.611,.072,.014,.081)
  box('rhodium',x,y,.254,.54,.536,.064,.016,.063)
  snow(x,y,.323,.202,'snow')
 if i in art['goals']:
  j=art['goals'].index(i)
  group('goal'+str(j),'east',(x,y,.187))
  ring(icecols[j],0,0,0,.304,.066,.037)
  star(icecols[j],0,0,.022,.174,.022,3+j)
for j,i in enumerate(art['ice']):
 x,y=grid(i,6,5,.632,.637,-.475)
 group('skate'+str(j),'east',(x,y,.224))
 cyl(D,0,0,.013,.262,.058)
 ring(G,0,0,.061,.262,.046,.033)
 pearl(icecols[j],0,0,.082,.216,.119,28)
 star('shell',0,0,.19,.131,.019,3+j)
for j in range(4):
 button('wind'+str(j),'east',2.021,(1.5-j)*.659,.127,.28,j)
group('thaw','east',(2.021,-1.621,.128))
mount(R,0,0,0,.21)
arc(I,0,0,.171,.09,-1.22,3.046,.016)
arrow(.088,-.015,.172,.065,0)
at('east');snow(2.03,1.588,.112,.223,G)

