# The plinth. Undercut below the radial hinges so each curved stave folds flat.
group('foot')
lathe(W,0,0,[(2.92,.114),(3.09,.132),(3.23,.186),(3.306,.28),(3.308,.341),(3.279,.38),(3.21,.407),(3.155,.455),(3.123,.633),(3.09,.676),(2.873,.776),(2.784,.846),(2.731,.88)],176)
for j in range(4):
 x,y=polar(2.47,j+.5,4)
 cyl(K,x,y,.003,.32,.131,.023);wire(B,x,y,.061,.319,.019,40)
for r,z,t,m in [(3.26,.22,.041,B),(3.301,.305,.034,G),(3.24,.4,.014,G),(3.17,.455,.027,B),(3.13,.614,.029,G),(3.109,.671,.015,B),(2.797,.833,.032,G),(2.76,.872,.016,B)]:
 wire(m,0,0,z,r,t,168,10)
ring(N,0,0,.479,3.166,.053,.118,.009,188)
for i in range(128):
 x,y=polar(3.166,i,128)
 ellipse(B,x,y,.535,.041,.013,.039,-T*i/128,10,6)
ring(E,0,0,.854,2.731,.62,.045,.012,144)
for r in [2.667,2.594,2.263,2.191]:wire(B,0,0,.90,r,.01,136)
ticks(G,0,0,.901,2.566,144,.014,.254,.006,2)
cyl(N,0,0,.871,2.19,.038,n=120)
for j in range(4):
 a=j*P
 at('foot')
 # pierced cast hinge with copper trunnions
 for sign in [-1,1]:
  x,y=radial(.62*sign,-2.846,a)
  # Cast hinge saddle with a flared foot and bolted front plate.
  box(D,x,y,.655,.318,.472,.107,.021,.062,a)
  box(B,x,y,.737,.269,.421,.258,.031,.06,a)
  u,v=radial(.62*sign,-3.025,a)
  group('saddle%d_%d'%(j,sign),'foot',(u,v,.735),(P,0,a))
  shape(D,[(-.128,.006),(.128,.006),(.108,.071),(.101,.195),(-.101,.195),(-.108,.071)],0,.038,.009)
  box(G,0,.024,.027,.244,.027,.021,.004,.009)
  screw(0,.094,.038,.041)
  at('foot')
  x,y=radial(.62*sign,-2.96,a)
  group('bear%d_%d'%(j,sign),'foot',(x,y,1.04),(0,P,a))
  cyl(D,0,0,-.166,.183,.332,.022)
  # Machined axle cap faces away from the barrel on both sides.
  group('pintle%d_%d'%(j,sign),'bear%d_%d'%(j,sign),(0,0,.169*sign),(0,0 if sign>0 else pi,0))
  lathe(B,0,0,[(.137,0),(.14,.009),(.128,.026),(.105,.037),(.083,.04)],48)
  cyl(N,0,0,.035,.096,.013,.004,36)
  wire(G,0,0,.041,.097,.008,40)
  screw(0,0,.047,.057)
  at('bear%d_%d'%(j,sign))
  cyl(G,0,0,-.172,.139,.345,.016)
  for s in [-1,1]:wire(G,0,0,.122*s,.185,.018,28)
  at('foot')
 a+=pi/4;x,y=radial(0,-2.962,a)
 ring(D,x,y,.662,.289,.112,.284,.016,48)
 wire(G,x,y,.786,.29,.016,48)
 ring(G,x,y,.92,.281,.107,.059,.012,56)
 cyl(Q,x,y,.808,.179,.009,n=36)
 # column with a bayonet plug in the shallow mortise
 key=[2,0,3,1][j]
 group('post'+str(j),'foot',(x,y,.965),(0,0,a))
 cyl(D,0,0,.011,.211,3.017,.021,48)
 for k in range(12):
  xx,yy=polar(.205,k,12)
  if k in [5,6,7] and j==0:continue
  cyl(G if k%2==0 else B,xx,yy,.438,.024,2.102,.009,12)
 for sign in [1,-1]:
  for m,z,r,h in [(G,.015,.245,.072),(N,.08,.237,.094),(B,.164,.264,.055),(G,.219,.248,.048),(E,.26,.215,.119),(B,.37,.238,.071),(G,.439,.228,.029),(G,.515,.216,.016)]:
   cyl(m,0,0,z if sign==1 else 3.039-z-h,r,h,.012,40)
  for k in range(16):
   xx,yy=polar(.229,k,16);pearl(I,xx,yy,.126 if sign==1 else 2.913,.024,.026,9)
 cyl(K,0,0,-.062,.154,.086,.012)
 # Threaded dust cap, unscrewed in the player's hands
 group('boot'+str(j),'post'+str(j))
 lathe(B,0,0,[(.127,-.132),(.15,-.124),(.167,-.112),(.167,-.014),(.194,.002),(.194,.026),(.16,.025),(.156,-.116)],36)
 for k in range(18):
  xx,yy=polar(.163,k,18)
  cyl(G,xx,yy,-.108,.009,.095,.003,8)
 cyl(G,0,0,-.14,.137,.019,.006,40)
 group('bootmark'+str(j),'boot'+str(j),(0,0,-.139),(pi,0,0))
 wire(E,0,0,.003,.106,.014,36)
 for s in [-1,1]:
  curl(G,[(s*.062,0),(s*.062,s*.088),(-s*.029,s*.081),(-s*.044,s*.039)],.013,.01,10,6)
  box(G,-s*.043,s*.047,.013,.032,.032,.016,.003,.006,pi/4)
 # Stamped male ends
 group('end'+str(j),'post'+str(j),(0,0,-.06),(pi,0,0))
 glyph(key,0,0,0,.129,G)
 vm=buf[(part,G)][0]
 for idx,(xx,yy,zz) in enumerate(vm):vm[idx]=(xx,yy,zz*5.4)
 face('cap'+str(j),'post'+str(j),0,.197,2.22)
 gem(0,0,.009,.155,[J,R,I,V][j],.54)
 wire(B,0,0,.054,.165,.016,42,7)
 if j==0:
  # slim pin slotted against the front flute
  box(K,0,-.89,-.022,.209,1.631,.05,.018,.096)
  for py in [-1.55,-.53]:
   box(B,0,py,.017,.224,.093,.08,.012,.036)
   for px in [-.086,.086]:cyl(G,px,py,.089,.021,.016,.003,14)
  group('fork','cap0',(0,-.98,.123))
  for s in [-1,1]:
   x=.072*s
   line(G,[(x,-.727,0),(x,-.26,0),(x,.39,0)],.029,12)
   pearl(G,x,-.731,0,.028,.028,12)
   curl(G,[(x,.37),(x,.443),(.195*s,.44),(.176*s,.58)],0,.026)
  wire(G,0,.604,0,.178,.028,54,10)
  wire(B,0,.604,.004,.126,.012,48,6)
  gem(0,.604,-.022,.083,U,.59,n=28)
  for s in [-1,1]:line(B,[(.102*s,.601,0),(.144*s,.601,0)],.026,7)
  box(B,0,.32,0,.201,.099,.05,.01,.042)
  for y in [.284,.351]:box(G,0,y,.032,.187,.017,.015,.004,.007)
  for s in [-1,1]:box(G,s*.18,.60,0,.071,.071,.036,.01,.016,pi/4)
 # Stave, curved in local space. The keeper and any live flower are separate bodies.
def stave(j):
 a=j*P;name='door'+str(j)
 face(name,'foot',a,2.96,1.04)
 # wrapped solid using segmented profile
 r=3.026;w=2.095
 rows=[]
 for k in range(73):
  x=-w+2*w*k/72
  rows.append([(x,y,z) for y,z in [(0,-.116),(.022,-.139),(2.950,-.139),(2.967,-.122),(2.967,-.019),(2.946,.002),(.022,.002),(0,-.019)]])
 join(W,rows)
 for side in [1,-1]:
  xs=side*1.971
  box(D,side*2.055,1.475,-.128,.076,2.943,.138,.006,.012)
  box(B,side*2.041,1.475,.008,.017,2.909,.012,.004,.005)
  box(B,xs,1.475,-.135,.086,2.95,.173,.011,.021)
  for t in [.156,1.473,2.794]:screw(xs,t,.037,.032)
 for z0,z1,m in [(.001,.027,N),(.027,.038,E)]:
  ww=1.9 if m==N else 1.794;hh=1.396 if m==N else 1.29
  join(m,[[(x,1.475+y,z) for y,z in [(-hh,z0),(hh,z0),(hh,z1),(-hh,z1)]] for x in [-ww+2*ww*k/64 for k in range(65)]])
 for wi,hi,z,t,m in [(1.903,1.403,.023,.022,B),(1.799,1.295,.045,.016,G),(1.747,1.242,.046,.006,G)]:
  for s in [-1,1]:
   line(m,[(s*wi,1.475+y,z) for y in [-hi,hi]],t,8)
   line(m,[(wi*(k/24-1),1.475+s*hi,z) for k in range(49)],t,8)
 # Art Nouveau floral marquetry. The two vines sweep into a single calyx
 for s in [-1,1]:
  def pts(*pairs):return [(s*x,y) for x,y in pairs]
  def sprig(p,v,t=.022,m=G):
   for i in range(0,len(p)-1,3):
    curl(m,p[i:i+4],v,t,24)
  p=pts((0,.29),(.95,.31),(1.61,.71),(1.57,1.71),(1.55,2.33),(.92,2.52),(.718,1.95),(.603,1.607),(1.1,1.411),(1.134,1.791))
  sprig(p,.056,.035,B);sprig(p,.083,.011,G)
  gem(*p[-1],.067,.066,I,.45,n=16)
  p=pts((.045,.304),(.173,.945),(1.305,.545),(1.303,1.245),(1.301,1.51),(.957,1.54),(.952,1.332))
  sprig(p,.051,.019)
  gem(*p[-1],.055,.048,U,.72,n=16)
  sprig(pts((1.56,1.77),(1.59,2.62),(.842,2.274),(.678,2.711)),.047,.014)
  sprig(pts((1.591,.322),(1.05,.366),(1.186,.52),(.41,.32)),.046,.014)
  for coords,t,mat in [
   ([(.118,.375),(.33,1.172),(.86,.784),(.842,1.382)],.116,J),
   ([(.066,.367),(.34,.856),(.414,1.057),(.326,1.313)],.085,'olive'),
   ([(.504,.724),(.853,.541),(1.08,.83),(1.187,1.074)],.094,F),
   ([(1.214,.663),(1.589,.679),(1.588,.898),(1.635,1.246)],.082,M),
   ([(1.575,2.292),(1.39,2.496),(1.218,2.502),(1.094,2.567)],.064,M),
   ([(1.412,1.974),(1.372,1.642),(1.416,1.597),(1.293,1.451)],.064,'olive'),
   ([(.263,2.025),(.508,2.095),(.41,2.404),(.694,2.561)],.094,F)]:
   foliage(mat,curve(*pts(*coords),28),.037,t,.067)
  for x,y in [(1.565,.45),(1.597,2.519),(.608,1.28)]:gem(s*x,y,.052,.077,I,.47,n=18)
  bloom(1.147*s,2.025,.053,.202,5,I,B,0)
  for k in range(7):
   x=.39+.176*k
   pearl(G,s*x,.379+.215*(1-k/6)**2,.045,.019,.017,14)
  for k in range(4):pearl(I,s*(.175+.102*k),2.595,.048,.031,.022,16)
  curl(G,pts((.051,.29),(.15,1.175),(.033,1.222),(0,1.67)),.048,.016)
  curl(G,pts((0,2.348),(.225,2.386),(.225,2.6),(0,2.66)),.046,.016)
 gem(0,.32,.053,.117,J)
 gem(0,2.53,.051,.073,flowers[j][1])
 for t in [0,1]:
  a0=.12+.001*t
  for i in range(-15,16):
   x=i*.117
   box(G,x,2.829 if t else .12,.025,.038,.038,.014,.002,.003,pi/4)
 # Flower boss sits on a real plunger.
 cyl(B,0,1.725,.035,.576,.074,.015,96)
 wire(G,0,1.725,.108,.572,.014,72)
 wrap(name,r,2.96)
 # Solid folded returns terminate on a mitre, covering the entire gap behind
 # each removable post. The outer corners sweep clear of the post collars.
 group('return'+str(j),name,(0,0,0),(-P,0,0))
 for sgn in (-1,1):
  def blank(points):return [(sgn*x,2.96-d) for x,d in points]
  shape(W,blank([(1.719,1.719),(1.784,1.784),(1.784,2.268),(1.858,2.309),(1.774,2.360),(1.719,2.296)]),0,2.967)
  # A rounded brass arris protects the long corner seam. Both faces of the
  # folded edge carry recessed flutes, with a screw at either end of the rail.
  shape(B,blank([(1.718,1.719),(1.784,1.784),(1.784,1.819),(1.718,1.756)]),.003,2.961,.003)
  shape(D,blank([(1.783,1.79),(1.79,1.812),(1.79,2.251),(1.783,2.264)]),.018,2.926,.002)
  for hand in [-1,1]:
   # Local X is the length of the rail, local Y its depth.
   group('edging%d_%d_%d'%(j,sgn,hand),'return'+str(j),(sgn*(1.789 if hand>0 else 1.72),.931,1.4835),(0,sgn*hand*P,0))
   box(B,0,0,-.003,2.912,.417,.009,.003,.042)
   box(N,0,0,.004,2.869,.377,.006,.002,.035)
   swage(G,0,0,.009,2.823,.331,.091,.007)
   for turn in [-1,1]:
    screw(1.297*turn,0,.009,.037)
    for v in [-1,1]:
     curl(B,[(1.31*turn,v*.066),(1.182*turn,v*.131),(1.134*turn,v*.094),(.828*turn,v*.094)],.011,.007,14,7)
     line(B,[(0,v*.094,.011),(.831*turn,v*.094,.011)],.006,7)
    path=curve((.079*turn,0),(.37*turn,.048*turn),(.736*turn,-.048*turn),(1.162*turn,0),24)
    foliage(E,path,.01,.053,.011,None)
    line(G,[(x,y,.019) for x,y in path],.005,6)
   pearl(G,0,0,.011,.032,.012,20)
   at('return'+str(j))
  # Brass edging over the exposed end grain, slightly proud of the wood.
  for u in [-.0006,2.9556]:
   shape(B,blank([(1.717,1.72),(1.785,1.788),(1.788,2.268),(1.858,2.309),(1.774,2.36),(1.717,2.297)]),u,.012,.002)
 # A matching plinth rail closes the underside up to the hinge line.
 group('sill'+str(j),'foot',(0,0,0),(0,0,a))
 def edge(rad,x,n=64):
  end=math.asin(x/rad)
  return [(rad*sin(b),-rad*cos(b)) for k in range(n+1) for b in [(2*k/n-1)*end]]
 shape(W,edge(2.935,1.784)+[(1.784,-1.784),(1.719,-1.719)]+edge(2.762,1.719)[::-1]+[(-1.719,-1.719),(-1.784,-1.784)],.719,.321)
 for z,t,m in [(.813,.017,B),(.863,.009,G),(.996,.013,B),(1.022,.006,D)]:
  line(m,[(x,y,z) for x,y in edge(2.937,1.776)],t,9)
 shape(N,edge(2.946,1.775)+edge(2.929,1.767)[::-1],.881,.092)
 for sgn in [-1,1]:
  for k in range(10):
   b=sgn*(.307+.034*k)
   box(G,2.949*sin(b),-2.949*cos(b),.914,.042,.016,.029,.005,.006,b)
 # Brass scuff strips on the fixed sill continue to the post sockets.
 for side in [-1,1]:
  shape(D,[(side*x,-y) for x,y in [(1.782,1.801),(1.792,1.815),(1.792,2.339),(1.782,2.353)]],.761,.275,.004)
  for h in [.813,.994]:
   line(B,[(side*1.794,-y,h) for y in [1.839,2.33]],.008,8)
 group('button'+str(j),name,(0,1.725,.168))
 # Telescoping bronze skirt, deep enough to meet the wrapped seat on the flanks.
 cyl(K,0,0,-.057,.517,.081,.009,88)
 wire(B,0,0,.005,.515,.005,88,7)
 cyl(N,0,0,.017,.513,.028,.008,64)
 wire(G,0,0,.039,.509,.016,72,8)
 n,mat=flowers[j]
 bloom(0,0,.041,.482,n,mat)
 group('hinge'+str(j),name,(0,0,0),(0,P,0))
 # Low central waist gives the winding shafts room to pass over the hinge.
 cyl(K,0,0,-.778,.071,1.556,.008,44)
 for d in [-1,1]:
  profile=[(.069,.164),(.082,.206),(.109,.239),(.144,.264),(.152,.292),(.152,.413),(.129,.437)]
  lathe(B,0,0,[(rad,d*h) for rad,h in profile[::d]],40)
  for offs,r0 in [(.218,.093),(.291,.153),(.333,.153),(.398,.153)]:wire(G,0,0,offs*d,r0,.009,40)
  cyl(N,0,0,d*.365-.024,.153,.048,.003,40)
  wire(G,0,0,d*.147,.072,.004,40)
for j in range(4):stave(j)
group('table')
cyl(W,0,0,-.458,8.91,.441,.121,180)
cyl('leather',0,0,-.087,7.884,.085,.024,200)
for r in [3.84,3.895,4.206,6.873,6.94,7.63,7.713,7.86,8.614]:wire(D,0,0,-.008,r,.013,210)
for j in range(44):
 a=j*T/44
 for side in [1,-1]:
  line(D,[(*polar(7.274+side*.308*sin(pi*i/32),j+i/32,44),-.006) for i in range(33)],.01,5)
 x,y=polar(7.276,j+.5,44);star(B,x,y,-.002,.152,.004,4,j*8/44)
ticks(D,0,0,-.001,4.146,168,.011,.195,.003,3)
