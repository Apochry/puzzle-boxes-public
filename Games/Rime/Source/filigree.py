# Harp bells. Each is a lathed shell with a separate clapper.
for i,x in enumerate([.138,.787,1.436,2.085,2.734]):
 top=1.77+math.sqrt(3.25**2-x*x)
 y=2.046+.207*i
 at('arch')
 line(G,[(x,top,.064),(x,y+.22,.064)],.016,8)
 pearl(B,x,top,.064,.059,.081,16)
 group('chime'+str(i),'arch',(x,y+.318,.064),(-H,0,0))
 r=.283-i*.016
 lathe(G,0,0,[(r,-.466),(r*1.014,-.423),(r*.787,-.371),(r*.657,-.26),(r*.57,-.08),(r*.448,-.034),(r*.248,-.013),(r*.241,.044)],44)
 wire(B,0,0,-.436,r,.023,44)
 wire(R,0,0,-.381,r*.816,.023,44)
 wire(G,0,0,-.118,r*.587,.016,44)
 pearl(G,0,0,-.497,.068,.082,18)
 pearl('lamp',0,0,.032,.053,.055,16)
 group('chimeTag'+str(i),'chime'+str(i),(0,-.186,-.248),(H,0,0))
 medallion(0,0,0,.108,'garnet')
 pips(i+1,0,0,.081,.057,'shell',.018)
# The point on the plinth where the two parts meet
for i,v in enumerate([0,1,1,0,1,0,0,1,0,1]):
 t=(i-4.5)*.142
 group('beat'+str(i),'plinth',(2.326*sin(t),-2.326*cos(t),.188),(H,0,t))
 cyl(D,0,0,0,.139,.084)
 ring(G if v==0 else S,0,0,.071,.134,.029,.036)
 pearl('amber' if not v else 'ice',0,0,.109,.092,.055,20)
at('plinth')
for i in [-1,1]:
 group('part'+str(i),'plinth',(i*1.698,-1.589,.187),(H,0,i*.817))
 medallion(0,0,0,.139,E)
 arrow(0,0,.093,.092,1)
for i,notes in enumerate([[0,2,4,1,3],[3,1,2,0,4]]):
 par='desk'+str(3-i*2)
 at(par)
 m='ice' if i else 'amber'
 for k in range(5):
  y=(k-2)*.322
  line(B,[(-1.253,y,.096),(1.253,y,.096)],.009)
  x=(k-2)*.485;v=(notes[k]-2)*.322
  cyl(G if not i else S,x,v,.096,.133,.018,.004,28)
  cyl(N,x,v,.113,.122,.01,.002,28)
  pips(notes[k]+1,x,v,.124,.071,m,.021)
  box(m,x+.129,v+.136,.098,.014,.287,.013,.003)
 arrow(-1.375,0,.104,.127,1,m)
 crest(1-i,0,1.053,.104,.21)
 for k in range(5):pearl(m,(k-2)*.184,-1.041,.114,.041,.037)
# captive guide rails for both travelling beds
for i in [-1,1]:
 for j in [-1,1]:
  group('brace%d%d'%(i,j),'case',(i*3.787,j*2.427,4.576))
  box(D,0,0,0,.44,.172,.128,.018,.051)
  cyl(B,0,0,-1.142,.093,1.155)
  cyl(G,0,0,-.111,.121,.132)
  for k in range(3):
   group('slider%d%d%d'%(i,j,k),'case',(i*(1.952+.066*k),j*2.433,4.53+.049*k))
   box(B if k!=1 else K,0,0,0,3.966,.11,.058,.012,.023)
# ribbing and a series of engraved star rivets around the sides of the plinth
for k in range(4):
 group('apron'+str(k),'case',[(0,-3.831,.618),(5.188,0,.618),(0,3.831,.618),(-5.188,0,.618)][k],(H,0,H*k))
 for i in range(-13 if k%2 else -18,14 if k%2 else 19):
  lozenge(G,i*.227,0,0,.061,.039)

# The drawer below the night train. Upper and lower beds lock into brass runners.
laces=json.load(open('lace.json'))
group('lace','case',(0,0,4.141))
box(D,0,0,-.21,8.016,4.967,.223,.043,.124)
box(R,0,0,-.004,7.942,4.897,.058,.012,.101)
box('fir',0,0,.051,7.701,4.708,.045,.015,.109)
for w,h in [(7.85,4.833),(7.656,4.655),(7.411,4.481)]:frame(G,0,0,.098,w,h,.016,.126)
def peg(j):return grid(j,8,5,.941,.936)
for i,(l,r) in enumerate(laces['edges']):
 x,y=peg(l);a,b=peg(r)
 at('lace')
 for t in [-1,1]:
  dx=(b-y)*t*.046;dy=(a-x)*t*.046
  line(B,[(x+dx,y+dy,.11),(a+dx,b+dy,.11)],.006)
 group('thread'+str(i),'lace',((x+a)/2,(y+b)/2,.151),(0,0,H if x==a else 0))
 for j in [0,1]:
  line(G if j else 'amber',[(u*.931,.014*sin(u*53+pi*j),.014*cos(u*53+pi*j)) for u in np.linspace(-.5,.5,46)],.021,6)
for i in range(40):
 x,y=peg(i)
 group('peg'+str(i),'lace',(x,y,.112))
 cyl(B,0,0,0,.092,.091)
 cyl(G,0,0,.068,.118,.052,.012,26)
 cyl(E if i else R,0,0,.119,.087,.025,.007,24)
 pearl('amber' if not i else 'shell',0,0,.15,.047,.037,14)
seed=json.load(open('seeds.json'))
for i,c in enumerate(laces['clues']):
 x,y=grid(i,7,4,.941,.936)
 at('lace')
 for d in [-1,1]:cyl(B,x+d*.346,y,.092,.044,.062,.008,14)
 group('spindle'+str(i),'lace',(x,y,.143))
 line(G,[(-.353,0,0),(.353,0,0)],.029)
 for d in [-1,1]:pearl(G,d*.346,0,0,.043,.043,12)
 group('bob'+str(i),'spindle'+str(i))
 cyl(B,0,0,-.037,.309,.074,.008,40)
 wire(G,0,0,.033,.288,.014,36)
 cyl('fir',0,0,.031,.276,.014,.003,36)
 if c!=-1:
  cyl(B,0,0,.041,.214,.027,.007,32)
  cyl(N,0,0,.066,.19,.023,.006,32)
  if c:pips(c,0,0,.094,.104,I,.039)
  else:wire(I,0,0,.104,.076,.017,24)
 else:
  for j in range(4):
   a,b=polar(.166,j+.5,4)
   lozenge('jade',a,b,.046,.061,.061)
 group('face'+str(i),'bob'+str(i),(0,0,0),(pi,0,0))
 cyl('black',0,0,.036,.288,.018,.004,40)
 wire(G,0,0,.043,.289,.014,40)
 j=next((q for q in range(7) if i in seed[q]),-1)
 if j==-1:
  for k in range(6):
   u,v=polar(.154,k,6)
   line('foil',[(u*.391,v*.391,.061),(u*1.495,v*1.495,.061)],.009)
   pearl('foil',u,v,.062,.023,.023,10)
  star(B,0,0,.059,.102,.019,6)
 else:
  g=j if seed[j][0]==i else (j+3)%7
  glyph(0,.105,.064,g,.134)
  for n in range(7):
   a,b=polar(.104,n,6) if n<6 else (0,0)
   cyl('lamp' if n==j else B,a,b-.118,.057,.045 if n==j else .022,.016,.003,14)
  wire(flower[g],0,0,.061,.266,.01,36)

group('shuttle','lace',(0,-2.226,.11))
box(B,0,0,0,1.329,.297,.051,.017,.056)
box(R,0,0,.048,1.212,.239,.033,.011,.037)
for i in [-1,0,1]:arrow(i*.366,0,.088,.101,2)
for d in [-1,1]:
 group('tongue'+str(d),'case',(d*3.919,0,3.943))
 box(K,0,0,-.113,.182,4.96,.115,.018,.044)

