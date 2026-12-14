# A sunset in maki-e, viewed through the rails of a tide gauge.
face('facade','case',0,2.268,2.429)
plate(INK,0,0,.004,7.073,2.221,.082,.106,.017)
rim(B,0,0,.063,7.091,2.246,.085,.132,.088,.015,10)
rim(D,0,0,.069,6.975,2.132,.078,.104,.062,.009)
contour(G,0,0,.141,7.072,2.227,.111,.012)
plate('indigo',0,0,.077,6.905,2.082,.033,.079)
contour(G,0,0,.135,6.858,2.019,.091,.009)
# Indigo sky, sunset, slender cloud banks, sloping islands in three strata
cyl(AU,1.472,.436,.102,.514,.015,.003,88)
cyl('red',1.472,.436,.112,.483,.012,.003,88)
wire(G,1.472,.436,.123,.485,.008,88)
for k in range(7):
 y=.134+.061*k
 span=sqrt(.48**2-(.436-y)**2)*(.74+.25*cos(2*k))
 plate('peach',1.472,y,.125,span*2,.006+.004*(7-k),.005,.004,.001,2)
for j,(x,y,r) in enumerate([(-2.468,.528,.731),(-1.718,.36,1.09),(-.892,.692,.592),(.074,.372,.738),(1.906,.538,.666),(2.674,.379,.662)]):cloud(x,y,.129,r,AU if j%2 else G)
for i in range(34):
 x=3.277*sin(i*9.123);y=.573+.362*(.47+.529*sin(i*3.579))
 if (.45<x<2.61) or (-1.44<x<-.38):continue
 if i%3:pearl(NA,x,y,.112,.012,.008,8)
 else:sparkle(x,y,.116,.031)
for x,y,r,a in [(-.126,.683,.141,.26),(.243,.811,.117,-.247),(.442,.639,.083,.21),(-2.021,.803,.092,-.274),(-1.622,.722,.073,-.358)]:
 bird(x,y,.141,r,NA,a)
# Snow on the old mountain
summit=[(-2.579,-.33),(-2.033,.228),(-1.746,.29),(-1.217,.84),(-1.072,.803),(-.911,.835),(-.569,.573),(-.304,.381),(.272,.209),(.679,.071),(.988,-.35)]
shape('mica',summit,.138,.013)
shape(O,summit[:2]+[(-1.455,.506),(-1.511,.335),(-1.241,.618),(-1.277,.491),(-1.067,.712),(-1.022,.561),(-.978,.656),(-.746,.465),(-.788,.589),(-.45,.334),(-.475,.424)]+summit[7:],.151,.009)
trace(G,summit,.151,.007)
for j in range(3):
 a=[(x,.091-j*.16+.157*sin(2.23*x+j*1.716)+.071*sin(4.361*x+j*2.31)+.015*cos(x*23+5*j)+.11*(abs(x)/3)**4) for i in range(123) for x in [-3.376+i*6.752/122]]
 shape(['celadon','sea',O][j],a+[(3.376,-.962),(-3.376,-.962)],.158+j*.008,.011)
 trace([G,'mica',B][j],a,.17+j*.008,.007)
# Small silhouettes of pine trees, sail specks, reeds and seabirds
def pine(x,y,z,r,m):
 dash(m,x,y,x,y+r,z,.007)
 for j in range(3):
  h=y+r*(.107+.213*j)
  poly(m,[(x+r*dx*.52*(1-j*.189),h+r*dy) for dx,dy in [(-1,0),(-.339,.118),(0,.482),(.461,.111),(.966,.038),(.062,.052)]],z,.007)
for x,y,r in [(-3.136,.013,.419),(-2.856,.167,.226),(-2.547,.093,.328),(2.514,-.026,.46),(2.199,.096,.244),(3.192,.042,.467)]:
 pine(x,y,.184,r,DP)
# Rings of rippling water
for j in range(4):
 for i in range(12):
  x=-3.076+i*.55+.04*(j%2);y=-.899+j*.105+.163*sin(i*6.6)
  for n in [0,1]:
   bridge(TQ if n==0 else AU,x,y,.189,.195+.036*n,.19,pi-.19,.006,16,5)
# A gate at the far shore
def torii(x,y,z,r):
 for s in [-1,1]:
  v=.44*s*r
  dash(VS,x+v*1.11,y-.109*r,x+v*.837,y+1.14*r,z,.067*r,10)
  dash(Y,x+v*1.11,y-.109*r,x+v*.837,y+1.14*r,z+.029*r,.038*r,8)
  box(B,x+v,y+.027*r,z-.079*r,.143*r,.229*r,.155*r,.01,.012)
 box(Y,x,y+.783*r,z-.02*r,1.286*r,.094*r,.094*r,.009,.016)
 box(Y,x,y+1.024*r,z-.038*r,1.416*r,.093*r,.116*r,.012,.019)
 pts=[(x+r*i*.082,y+1.144*r+r*.112*(i/10)**4,z+.01*r) for i in range(-10,11)]
 line(N,pts,.063*r,10)
 line(G,[(a,b+.05*r,c+.029*r) for a,b,c in pts],.019*r,8)
 box(B,x,y+.933*r,z+.071*r,.142*r,.269*r,.051*r,.006,.01)
 # A braided rope and paper streamers sit between the posts.
 for k in range(2):
  line(B if k else AU,[(x+r*.385*u,y+r*(.625+.089*u*u+.006*cos(t*.891+k*pi)),z+r*(.042+.006*sin(t*.891+k*pi))) for t in range(43) for u in [(t-21)/21]],r*.009,6)
 for k in [-1,0,1]:
  v=x+r*k*.18;h=y+r*(.625+.019*k*k)
  dash(G,v,h,v,h-r*.069,z+.045*r,r*.007)
  shape(NA,[(v+r*b,h+r*c) for b,c in [(-.022,-.055),(.022,-.063),(.012,-.112),(.033,-.119),(-.011,-.179),(-.014,-.128),(-.037,-.122)]],z+.044*r,.006)
torii(2.842,.062,.212,.592)
# Six brass carriages on parallel ways. Ring finials share enamel pair markings.
tides=[1,0,3,1,2,3,0,2]
for i,v in enumerate(tides):
 at('facade')
 x=(i-3.5)*.814
 fixed=i in [0,7]
 if not fixed:
  plate(D,x,-.294,.184,.145,1.12,.035,.07,.008)
  plate(INK,x,-.294,.215,.073,1.062,.018,.035,.004)
  for j in range(4):
   for s in [-1,1]:
    dy=-.571+j*.195
    dx=x+s*.325
    cyl(B,dx,dy,.148,.019,.053,0,10);stud(dx,dy,.199,.023,B)
    if j in [0,3]:dash(G,dx,dy,dx-.058*s,dy,.202,.006)
  for y in [.213,-.804]:stud(x,y,.215,.041)
 group('bar'+str(i),'facade',(x,-.255+v*.195,0))
 if not fixed:
  plate(B,0,-.253,.22,.176,.489,.083,.083,.01)
  plate(D,0,-.288,.298,.118,.293,.023,.045,.008)
  for s in [-1,1]:
   a=curve((.37*s,-.045),(.164*s,-.078),(.231*s,-.41),(0,-.382),22)
   ribbon(G,a,.273,lambda t:.023+.01*cos(2*pi*t),.042,False,9)
   a=curve((.289*s,-.1),(.179*s,-.14),(.158*s,-.237),(.113*s,-.057),12)
   foliage(B,a,.276,.038,.029,None)
  k=[0,0,1,2,0,2,1,0][i]
  cyl(D,0,-.316,.248,.169,.081,.012,40)
  cyl([Y,TQ,'bone'][k],0,-.316,.322,.151,.049,.011,44)
  wire(G,0,-.316,.362,.152,.014,40,8)
  token(k,0,-.316,.372,.114,NA if k!=2 else VS)
  for s in [-1,1]:
   for j in range(3):stud(s*(.229+.045*j),-.063,.38,.012,G)
 else:
  for s in [-1,1]:
   plate(D,s*.266,-.398,.174,.119,.709,.124,.052,.013)
   plate(B,s*.266,-.11,.176,.164,.113,.144,.04,.009)
   stud(s*.266,-.11,.318,.042)
  for j in range(4):plate(B,0,-.248-j*.105,.211,.606,.063,.075,.028,.011)
 plate(D,0,-.021,.215,.802,.117,.157,.029,.011)
 plate(B,0,.001,.217,.801,.07,.165,.018,.008)
 box(G,0,.036,.21,.804,.025,.167,.005,.007)
 dash('strand',-.389,.014,.389,.014,.387,.009)
for i in range(7):
 group('joint'+str(i),'facade',((i-3)*.814,-.255+.195*tides[i],.39))
 pearl('lamp',0,.018,0,.033,.019,12)
at('facade')
for s in [-1,1]:
 for j in [-1,1]:screw(s*3.423,j*1.017,.132,.049)
 for i in range(8):stud(s*3.472,-.841+.24*i,.146,.022)
# Broad-beamed junk with a counter, three ribs and reefed silk sails.
group('junk','case',(-2.849,-2.679,2.429-.255+.195+.05))
def vessel():
 # Brass skid sits on the track and carries the weight of the hull.
 plate(D,0,0,-.007,.447,.135,.022,.063,.005)
 plate(B,0,0,.009,.469,.143,.012,.067,.003)
 rows=[]
 for h,w,r in [(0,.226,.037),(.029,.266,.081),(.11,.348,.111),(.16,.379,.129)]:
  rows.append([(w*cos(t),r*sin(t),h+(.019+.056*(h/.16))*abs(cos(t))**4-.016*cos(t)) for i in range(48) for t in [i*T/48]])
 join(VS,rows,False,False)
 geom(D,rows[0],[tuple(reversed(range(48)))])
 # a cambered deck with a raised edge
 for i in range(2):
  r=rows[3-i];line(G,r+r[:1],.012,8)
 for j in range(24):
  q=[rows[3][j],rows[3][j+1],rows[3][(47-j)%48],rows[3][(48-j)%48]]
  geom(B,q,[(0,1,2,3)])
 # Gold planking follows the sheer. Three rounded cabin windows sit just above the wale.
 for k in range(-4,5):
  xx=k*.071; w=.12*sqrt(1-(xx/.379)**2)
  z=.16+.075*(xx/.379)**4-.016*xx/.379
  line(D,[(xx,-w,z+.001),(xx,w,z+.001)],.0029,5)
 for s in [-1,1]:
  line(G,[(x,s*.091*sin(a),.064+.051*cos(a)**4-.016*cos(a)) for i in range(37) for a in [pi*i/36] for x in [.301*cos(a)]],.004,7)
  for k in range(-2,3):
   xx=.077*k
   vv=s*.116*sqrt(1-(xx/.361)**2)
   zz=.139-.016*xx/.361
   ellipse(B,xx,vv,zz,.023,.009,.021,0,16,9)
   ellipse('lamp',xx,vv+s*.006,zz,.013,.008,.013,0,16,8)
 for s in [-1,1]:
  line(G,[(s*.276,.008,.166),(s*.298,.008,.212),(s*.337,0,.253),(s*.36,0,.273)],.009,8)
  pearl(B,s*.36,0,.274,.013,None,12)
 plate(W,.025,.015,.159,.173,.142,.05,.016,.005)
 plate(B,.025,.015,.201,.188,.148,.009,.019,.002)
 for k in [-1,1]:
  for i in range(3):
   box('fire',.025+(i-1)*.045,.014+k*.071,.171,.03,.009,.021,.003,.003)
 for k in [-1,1]:
  for u in [-1,1]:line(B,[(.213*k,u*.08,.149),(.213*k,u*.08,.206)],.006,8)
  line(B,[(-.213,k*.08,.206),(.213,k*.08,.206)],.005,6)

 for x,sg,h in [(-.116,-1,.644),(.164,1,.492)]:
  cyl(D,x,0,.135,.018,h-.137,.004,16)
  for z in [.231,h-.078,h]:wire(G,x,0,z,.018,.006,14)
  pearl(U,x,0,h,.024,.029,12)
  line(B,[(.351*sg,0,.264),(x,0,h-.006)],.004,6)
  line(AU,[(.294*sg,.061,.168),(x,.02,h-.083)],.003,6)
  # Textile panels between the battens, easing out under wind
  def cloth(u,v):
   a=x+(u-.47)*(.289-.113*v)*(h/.626)+.028*v*v
   return a,-.018-.068*sin(pi*u)*(.914+.107*sin(pi*10*v)),.237+v*(h-.296)+.067*(u-.53)*v
  for j in range(5):
   front=[];back=[]
   for k in range(19):
    a,b,c=cloth(k/18,j/5);d,e,f=cloth(k/18,(j+1)/5)
    front.append((a,b,c));back.append((d,e,f))
   join(Y if x<0 else 'peach',[front+[(a,b+.009,c) for a,b,c in front[::-1]],back+[(a,b+.009,c) for a,b,c in back[::-1]]])
   line(G,front,.005,6)
   line(AU,[(aa,bb+.009,cc) for aa,bb,cc in front],.004,6)
  line(G,back,.005,6)
  for k in [0,1]:line(B,[cloth(k,j/5) for j in range(6)],.005,6)
  for j in [0,1,2,3,4,5]:
   for side in [0,1]:
    a,b,c=cloth(side,j/5)
    pearl(G,a,b,c,.007,None,9)
   a,b,c=cloth(.476,j/5)
   line(B,[(x,0,c),(a,b,c)],.0037,6)
  # Cut a crescent of pearl on the larger sail.
  if x<0:
   path=[]
   for i in range(28):
    a=2.21+3.807*i/27
    u=.452+.166*cos(a);v=.492+.126*sin(a)
    aa,bb,cc=cloth(u,v)
    path.append((aa,bb-.008,cc))
   vein(NA,path,lambda u:.001+.0078*sin(pi*u)**.75,8)
   aa,bb,cc=cloth(.517,.539)
   pearl('tsuki',aa,bb-.008,cc,.009,None,12)
  # Tapered pennants sewn around each spar
  line(G,[(x,0,h-.014),(x-.123,-.012,h-.025)],.005,6)
  rows=[]
  for i in range(13):
   u=i/12;dx=x-.116*u;dy=-.008+.021*sin(u*6);top=h-.019-.009*u
   rows.append([(dx,dy+v,top-w) for v,w in [(0,0),(-.005,0),(-.005,.039-.016*u),(0,.039-.016*u)]])
  join(Y,[q[::-1] for q in rows])
vessel()

