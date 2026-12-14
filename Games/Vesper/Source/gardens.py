# Slide beds, bolted end stops and the paired gardens
for d in sides:
 key='tray'+str(d)
 group(key,'trunk',(1.94*d,0,2.393))
 plate(W,0,0,.008,3.218,4.647,.181,.084,.019)
 plate(G,0,0,.154,3.222,4.648,.041,.081,.008)
 plate(AB,0,0,.187,3.141,4.591,.056,.075,.015)
 rim(B,0,0,.209,3.177,4.612,.155,.103,.091,.017)
 rim(G,0,0,.335,3.171,4.607,.043,.106,.083,.012)
 plate(MA if d==-1 else N,0,0,.228,3.031,4.443,.043,.062)
 contour(GT,0,0,.274,2.923,4.352,.071,.012)
 # Inner plug closes the full section when extended
 box(K,-d*1.665,0,.005,.153,4.652,1.037,.011)
 plate(B,-d*1.622,0,1.018,.096,4.657,.032,.017)
 for s in sides:
  for v in sides:screw(s*1.538,v*2.235,.38,.039)
  for j in range(8):
   stud(s*1.535,.561*(j-3.5),.381,.025)
 # Slide bearings attach to the inner face of each tower
 group('runner'+str(d),'case',(1.938*d,0,0))
 for s in sides:
  plate(D,0,2.034*s,2.236,3.286,.284,.166,.074,.019)
  plate(B,0,2.034*s,2.261,3.27,.301,.074,.064,.012)
 # Low-level telescoping girder pair
 for i in range(2):
  group('bridge'+str(d)+'_'+str(i),'case',(4.446*d,0,.812))
  for u in sides:
   z=.029+.188*i
   plate(D,0,2.249*u,z,2.235,.407,.186,.053,.016)
   plate(B,0,2.249*u,z+.032,2.251,.416,.109,.056,.011)
   plate(G,0,2.249*u,z+.082,2.249,.429,.026,.053,.007)
   for v in sides:screw(v*.94,2.249*u,z+.19,.061)
 # Diecast cheeks
 face('gardenEdge'+str(d),key,0,2.328,.141)
 filigree(0,0,.001,3.106,9,.092,G,CA if d<0 else VI,0)
def pips(x,y,z,t,n,m=G,metal=False):
 for i in range(n):
  dx,dy=([(a,b) for a in [-1,1] for b in [-1,0,1]] if n==6 else [(0,0),(-1,1),(1,-1),(-1,-1),(1,1)])[i+(0 if n%2 or n==6 else 1)]
  u=x+t*dx*.486;v=y+t*dy*.486
  if metal:cyl(D,u,v,z-.006,t*.213,.015,.004,18)
  pearl(m,u,v,z+.008 if metal else z,t*.147,t*.077,14)
holes=[2,7,1,18,27];gates={28:4,14:3,21:6,6:3,23:4,11:5,13:3}
group('paving','tray-1',(0,0,.269))
def boardxy(j):return ((j%5-2)*.553,(2.5-j//5)*.553)
for j in range(30):
 x,y=boardxy(j)
 group('flag'+str(j),'paving',(x,y,0))
 if j in holes:
  plate(ON,0,0,.002,.536,.536,.018,.039)
  contour(D,0,0,.02,.416,.416,.044,.017)
  for i in [-1,0,1]:
   for a,b in [(1,0),(0,1)]:
    dash(B,i*.09*a-.18*b,i*.09*b-.18*a,i*.09*a+.18*b,i*.09*b+.18*a,.03,.013)
  continue
 plate(B,0,0,0,.544,.544,.059,.043,.007)
 plate((RD if j in gates else [MA,E][j%2]),0,0,.054,.504,.504,.026,.047,.005)
 contour(GT,0,0,.079,.48,.48,.046,.007)
 if j in gates:
  diamond(AB,0,0,.08,.21,.21,.006)
  pips(0,0,.09,.188,gates[j],I)
 elif j in [9,29,0]:
  rosette(0,0,.086,.201,8,G,SA,0)
  diamond(SA,0,0,.097,.071,.096)
 elif j==4:
  badge(0,0,.087,.183,LA)
  rum(0,0,0,.11,.135,I)
 elif j==25:
  wire(GT,0,0,.083,.146,.009,40)
  star(GT,0,0,.082,.124,.007,4)
 else:
  gild(0,0,.081,.119,.119,.006,GT)
  stud(0,0,.078,.034)
at('paving')
for d in sides:
 for j in range(2):
  ivy(1.364*d,2.078*(-1)**j,.012,.335,-d,(-1)**(j+1),G,MI,0)
for i in range(3):
 at('paving')
 x=(i-1)*.578
 wire(G,x,1.91,.026,.169,.012,38)
 group('dieLight'+str(i),'paving',(x,1.91,.012))
 rosette(0,0,0,.143,8,GT,SA,1)
at('paving')
for j in range(6):
 x=(j-2.5)*.314
 plate(B,x,-1.919,.011,.273,.264,.032,.057)
 plate(AB,x,-1.919,.038,.239,.231,.016,.045)
 pips(x,-1.919,.053,.117,[1,6,2,5,3,4][j],I)
 if j%2==0:dash(GT,x-.098,-2.087,x+.412,-2.087,.032,.011)
group('die','paving',(*boardxy(25),.367))
# continuous bevels on every cube edge
plate(G,0,0,-.247,.494,.494,.494,.042,.031)
for i,(rx,ry,rz) in enumerate([(0,0,0),(0,P,0),(-P,0,0),(P,0,0),(0,-P,0),(pi,0,0)]):
 name='dieSide'+str(i)
 group(name,'die',(0,0,0),(rx,ry,rz))
 plate(I,0,0,.241,.438,.438,.014,.049,.005)
 contour(AT,0,0,.255,.396,.396,.042,.007,5)
 pips(0,0,.253,.209,i+1,MD if i==0 else UL,True)
# Heliostat, two sources. Enamel tokens denote cranks on a common axle.
group('heliostat','tray1',(0,0,.269))
mirrors=[4,15,16,19,0,2,33,3,32,24,22,21]
types=[1,0,-1,2,-1,3,3,-1,1,0,-1,2]
backslash=[0,1,0,1,0,1,1,1,0,0,0,0]
def lensxy(j):return ((j%5-2)*.54,(3-j//5)*.524)
for j in range(35):
 x,y=lensxy(j)
 at('heliostat')
 for step in [1,5]:
  if j+step<35 and (step==5 or j%5!=4):dash(GT,x,y,*lensxy(j+step),.012,.008)
 if j in mirrors:
  k=mirrors.index(j);t=types[k]
  cyl(D,x,y,0,.245,.058,.013,36)
  wire(G,x,y,.055,.227,.011,38)
  ticks(GT,x,y,.057,.206,24,.011,.027,.01,3)
  cyl(E if t<0 else [MD,LA,VI,'amethyst'][t],x,y,.051,.161,.029,n=30)
  group('reflector'+str(k),'heliostat',(x,y,.079),(0,0,(1-2*backslash[k])*pi/4))
  plate(B,0,0,0,.429,.067,.17,.031,.009)
  plate(S,0,0,.017,.389,.083,.144,.018,.008)
  plate(G,0,0,.143,.447,.091,.047,.031,.011)
  for d in sides:stud(.17*d,0,.191,.025)
  if t>=0:
   badge(0,0,.192,.095,[MD,LA,VI,'amethyst'][t])
   rum(t,0,0,.223,.063,I)
  else:stud(0,0,.187,.041)
 elif j in [27,9,11,23,12]:
  group('target'+str(j),'heliostat',(x,y,.012))
  medallion(0,0,0,.186,AB if j in [27,9,11] else MA)
  shard(SA if j in [27,9,11] else MI,0,0,.089,.117,1.018,10)
  for i in range(8):
   u,v=polar(.217,i,8);diamond(GT,u,v,.017,.026,.034)
 else:
  diamond(UL,x,y,.009,.115,.115,.01)
  gild(x,y,.018,.119,.119,.011,GT)
  rosette(x,y,.021,.081,6,GT,MI,0)
for i in range(2):
 d=i*2-1
 m=SA if not i else MI
 for j in range(2):
  x=d*(1.08 if not j else .54);y=2.002*(1 if j else -1)
  group(('well' if not j else 'finish')+str(i),'heliostat',(x,y,.029))
  plate(B,0,0,0,.426,.263,.266,.06,.014)
  plate(AB if not i else MA,0,0,.239,.36,.191,.052,.063)
  rum(i,0,0,.295,.084,m)
  ellipse(m,0,-(.146 if j else -.146),.134,.111,.056,.084,0,18,12)
 at('heliostat')
 ivy(1.414*d,2.098,.021,.396,-d,-1,GT,m,0)
for j in range(2):
 coloradd('sunray'+str(j),'ff9c22' if j==0 else '45ffef',.06,.14)
 for k in range(28):
  name='beam'+str(j)+'_'+str(k)
  group(name,'heliostat')
  if k==0:line('sunray'+str(j),[(0,0,0),(1,0,0)],.018,8)
  else:replicas.append((name,'beam'+str(j)+'_0'))
  parts[name].scale=(.0001,)*3

