# The two paths, high relief over a sunset in pietra dura
face('front','trunk',0,2.858,2.887)
plate(D,0,0,0,7.061,2.66,.064,.101,.019)
plate(AB,0,0,.06,7.009,2.602,.049,.116)
rim(B,0,0,.091,6.974,2.573,.049,.136,.072)
contour(G,0,0,.137,6.927,2.524,.119,.014)
plate(UL,0,0,.1,6.74,2.358,.03,.106)
contour(GT,0,0,.133,6.768,2.382,.108,.012)
for d in sides:
 for v in sides:
  screw(d*3.408,v*1.212,.14,.044)
# banded sunset and distant hills
def hill(m,pts,z):
 shape(m,[(-3.324,-1.126)]+pts+[(3.324,-1.126)],z,.008)
def skyline(m,z,amp,base,freq,phase):
 path=[(x,base+amp*(.72*sin(phase+x*freq)+.16*sin(x*freq*2.71)+.09*cos(x*6.731))) for x in [3.32*(i/65-1) for i in range(131)]]
 hill(m,path,z)
 trace(GT,path,z+.006,.006,5)
skyline('haze',.13,.12,.869,2.62,.8)
skyline(PF,.14,.059,.653,5.32,1.57)
cyl(SA,0,0,.152,.932,.006,0,86)
cyl(FL,0,0,.157,.818,.006,0,86)
for j in range(44):
 a=T*j/44;dash(G,*polar(.937,j,44),*polar(.995+.117*(j%2),j,44),.16,.011,5)
skyline(CA,.166,.218,.324,3,.38)
skyline('madder',.179,.243,.161,2.37,1.7)
skyline(AB,.191,.265,-.063,2.79,.18)
skyline(MA,.202,.201,-.383,2.48,3)
skyline(N,.213,.207,-.639,2.34,.91)
skyline(E,.224,.095,-.987,3,.054)
# The miniature cypresses, gardens and minarets
for d in sides:
 for j in range(41):
  x=d*random.uniform(.616,3.231);y=random.uniform(.788,1.119)
  star(I,x,y,.17,random.uniform(.009,.038),.006)
 for i in range(9):
  x=d*(.782+i*.286);y=-.72+.212*sin(i*.53+.4);h=random.uniform(.203,.682)
  dash(GT,x,y,x,y+h,.224,.016)
  leaf(curve((x,y+.037),(x+.06,y+h*.5),(x-.052,y+h*.42),(x,y+h),12),.229,.087,.024,VI if i%2 else E)
  dash(GT,x,y,x,y+h*.83,.251,.006)
 for i in range(4):
  x=d*(1.042+.642*i);y=-.1+.064*cos(i*3.28);h=.222+.065*(i%2)
  plate(GT,x,y,.225,.113,.356,.009,.019,.002)
  diamond(SA,x,y+h*.77,.227,.092,.121)
  star(I,x,y+h*.77+.171,.23,.059,.012)
  for v in sides:
   plate(AB,x+v*.023,y+.031,.235,.022,.087,.007,.009)
 for i in range(5):
  rosette(d*(.671+i*.533),-1.021,.239,.086,6,GT,PF,0)
  for v in sides:
   leaf(curve((d*(.671+i*.533),-1.061),(d*(.671+i*.533)+.093*v,-1.01),(d*(.671+i*.533)+.153*v,-1.103),(d*(.671+i*.533)+.243*v,-.966),8),.24,.025,.011,MI)
def hartXY(j,v):
 return ([-1.884,1.884][j]+(v%5-2)*.536,(1.5-v//5)*.468)
trails=json.load(open('trails.json'))
for j,g in enumerate(trails):
 for a,b in g:
  x,y=hartXY(j,a);u,v=hartXY(j,b)
  for m,w,z in [(D,.091,.256),(G,.078,.276),(ON,.043,.289)]:
   plate(m,(x+u)*.5,(y+v)*.5,z,abs(x-u)+w,abs(y-v)+w,.021,w*.35,.004,3)
 for i in range(20):
  x,y=hartXY(j,i)
  cyl(B,x,y,.241,.084,.061,.008,20)
  cyl(ON,x,y,.301,.063,.011,.003,20)
  wire(G,x,y,.308,.07,.007,22)
  pearl(B,x,y,.313,.022,.013,10)
  if i==[4,0][j]:
   group('oasis'+str(j),'front',(x,y,.29))
   rosette(0,0,0,.203,8,I if not j else SA,VI,0)
   wire(G,0,0,.009,.202,.009,40)
   at('front')
 # Gazelles of silver & gold. Swept horns and divided hooves.
 group('hart'+str(j),'front',(*hartXY(j,[15,19][j]),.367))
 m='cream' if not j else SA
 cyl(D,0,0,-.052,.116,.081,.014,28)
 wire(G,0,0,.026,.11,.012,28)
 cyl(AB,0,0,.021,.098,.016,n=24)
 ellipse(m,-.011,.001,.081,.134,.059,.05,-.048,22,14)
 ellipse(m,.094,.062,.079,.043,.097,.039,-.328,18,12)
 ellipse(m,.136,.137,.08,.066,.032,.034,-.229,20,10)
 pearl(ON,.128,.143,.112,.011,n=10)
 ellipse(K,.19,.122,.084,.012,.013,.017,n=12,steps=8)
 for u in [-1,1]:
  p=[(.107,.15),(.077,.213),(.023+u*.023,.165),(-.004+.016*u,.249)]
  ribbon(G,curve(*p,14),.085+.021*u,lambda t:.014*(1.02-t),.011)
  for k in sides:
   a=k*.072+u*.019
   q=[(a,.007),(a-.038,-.031),(a+k*.045,-.087),(a+k*.06+u*.021,-.152)]
   ribbon(m,curve(*q,12),.083+u*.029,lambda t:.025-.017*t,.012)
   ellipse(D,*q[-1],.089+u*.029,.019,.011,.012,-.09,10,6)
 leaf(curve((-.133,.003),(-.158,.006),(-.181,.018),(-.205,.066),10),.075,.019,.017,m)
 ellipse(m,.069,.134,.112,.046,.016,.015,-.314,12,8)
 gem(.048,.013,.118,.026,LA if j==0 else MD,n=12)
 if j:
  for (name,mat),(v,f) in buf.items():
   if name=='hart1':
    for i,(x,y,z) in enumerate(v):v[i]=(-x,y,z)
    f[:]=[tuple(reversed(a)) for a in f]
 at('front')
# Compass drive
cyl(D,0,0,.209,.54,.106,.017,72)
cyl(MA,0,0,.298,.499,.038,.012,72)
for r in [.489,.525,.187]:wire(G,0,0,.327,r,.011,72)
for i in range(4):
 a=-P*i
 x,y=polar(.32,i,4)
 group('windrose'+str(i),'front',(x,y,.325),(0,0,a))
 pts=[(-.19,-.024),(-.138,.094),(0,.174),(.138,.094),(.19,-.024),(0,-.089)]
 shape(B,pts,0,.08,.018)
 loop(G,pts,.067,.009)
 rum(4,0,.024,.081,.127,I)
 at('front')
 x,y=polar(.382,i+.5,4);rosette(x,y,.334,.076,6,G,MD,0)
group('rewind','front',(0,0,.328))
medallion(0,0,0,.166,MD)
bridge(G,0,0,.085,.081,-1.88,3.71,.012,27,8)
shape(I,[(-.108,-.011),(-.044,-.087),(-.017,-.009)],.085,.017)
gem(0,0,.078,.029,SA,n=15)
# Pocket drawer. A pair of settings leave their witnesses on the velvet.
group('drawer','trunk',(0,-2.859,.979))
plate(W,0,.938,0,5.441,1.911,.151,.053,.017)
plate('velvet',0,.954,.147,5.375,1.826,.047,.049,.011)
rim(B,0,.937,.103,5.437,1.923,.292,.07,.084,.012)
rim(G,0,.937,.388,5.437,1.923,.021,.07,.084,.005)
for d in sides:
 x=d*1.34;y=.966
 cyl(AB,x,y,.19,.806,.041,.009,70)
 for r in [.807,.767]:wire(GT,x,y,.23,r,.009,76)
 for u in sides:
  for v in sides:ivy(x+u*1.159,y+v*.738,.2,.451,-u,-v,GT,CA,0)
 for j in range(8):
  u,v=polar(.648,j,8)
  diamond(GT,x+u,y+v,.231,.034,.045)
  if j in ([6,1,4] if d==-1 else [3,7,2]):
   k=([6,1,4] if d==-1 else [3,7,2]).index(j)
   m=[MI,PF,I][k]
   u,v=polar(.553,j,8)
   dash(m,x,y,x+u,y+v,.242,.017)
   badge(x+u,y+v,.239,.112,MA if not k else AB if k==1 else UL)
   rum([3,0,1][k],x+u,y+v,.264,.081,m)
 gem(x,y,.239,.075,SA,.43,n=20)
 group('key'+str(d),'drawer',(x,y,.301))
 cyl(D,0,0,-.043,.722,.071,.014,84)
 ticks(G,0,0,.031,.716,72,.011,.038,.01,9)
 for j,(r,m) in enumerate([(.668,MA),(.491,AB),(.314,UL)]):
  group('ward'+str(d)+'_'+str(j),'key'+str(d),(0,0,.03))
  ring(m,0,0,0,r,.167,.064,.009,69)
  wire(G,0,0,.066,r-.012,.011,72)
  wire(B,0,0,.061,r-.151,.009,60)
  for k in range(1,8):
   u,v=polar(r-.081,k,8)
   diamond(GT,u,v,.064,.026,.033)
  rum([3,0,1][j],0,r-.081,.067,.071,[MI,PF,I][j])
  at('key'+str(d))
 gem(0,0,.064,.131,SA,.481,n=22)
 at('drawer')
filigree(0,.94,.202,.817,3,.106,G,MI,0)
face('pull','drawer',0,.023,.298)
plate(D,0,0,-.05,5.978,.624,.12,.062,.018)
plate(AB,0,0,.045,5.856,.551,.041,.052)
contour(G,0,0,.079,5.914,.581,.057,.014)
contour(GT,0,0,.088,5.743,.478,.047,.008)
for d in sides:
 for i in range(5):
  u=d*(1.444+.298*i)
  gild(u,0,.091,.147,.164,.009,GT)
  rosette(u,0,.105,.098,6,G,CA if i%2 else MI,0)
 medallion(d*1.059,0,.081,.224,MA)
 lathe(B,d*1.059,0,[(.111,.134),(.134,.174),(.089,.217),(.067,.32),(.085,.396)],26)
 pearl(G,d*1.059,0,.422,.114,n=22)
 screw(d*1.059,0,.524,.049)
line(G,[(-1.059,0,.421),(1.059,0,.421)],.052,20)
line(MA,[(-.912,0,.421),(.912,0,.421)],.063,22)
for d in sides:
 for i in range(6):
  x=d*(.904-.057*i)
  line(G,[(x,0,.421),(x+d*.02,0,.421)],.079-i*.002,22)
group('bar','pull',(0,0,.102))
plate(B,0,.091,0,.292,.456,.086,.113,.012)
plate(G,0,.091,.072,.246,.398,.027,.092,.006)
shard(MD,0,.023,.102,.085)
at('front')
for d in sides:
 plate(RD,d*3.256,-1.62,-.03,.543,.559,.069,.049)
 contour(B,d*3.256,-1.62,.047,.497,.515,.062,.014)
 rosette(d*3.256,-1.62,.046,.216,8,GT,MI)

