# Intersecting ecliptics. The Crossings & the Lamp.
group('orrery','trunk',(0,0,3.57))
plate(ON,0,0,0,6.435,4.722,.028,.059,.008)
plate(UL,0,0,.018,6.353,4.638,.034,.106,.008)
contour(G,0,0,.051,6.281,4.565,.094,.011)
contour(GT,0,0,.054,6.162,4.457,.068,.009)
rrSun=1.574
centreSun=rrSun/sqrt(2)
def crossing(r,angle):
 return (r*centreSun+rrSun*sin(angle),rrSun*cos(angle))
# Damascened constellations around the two skies
for j in range(650):
 x=random.uniform(-3.027,3.027);y=random.uniform(-2.156,2.156)
 if min(abs(hypot(x-v*centreSun,y)-rrSun) for v in sides)<.22:continue
 if j%6==1:star(GT,x,y,.053,random.uniform(.022,.049),.006)
 else:cyl(I if j%3 else MI,x,y,.052,random.uniform(.004,.016),.007,0,6)
for d in sides:
 x=d*centreSun
 for u in sides:
  ivy(d*3.016,u*2.176,.055,.951,-d,-u,GT,MI if d==1 else CA)
 for u in sides:
  for j in range(5):
   a=P*(1 if d==-1 else -1)+.30*(j-2)
   px,py=x+u*.087+sin(a)*.574,u*(1.93+.049*cos(j))
   star(GT,px,py,.062,.046,.006)
 group('sky'+str(d),'orrery',(x,0,.054))
 # gilt flames on the sun, chased crescent in the night sky
 if d<0:
  for j in range(32):
   a=T*j/32
   p=curve(*[radial(x,y,a) for x,y in [(0,.34),(.145,.714),(-.125,.735),(0,.937 if j%2 else 1.034)]],14)
   leaf(p,.026,.063,.023,SA if j%2 else GT)
  ring(G,0,0,.036,.665,.057,.027,.009,72)
 else:
  rum(1,0,0,.007,1.025,'shell')
  for j in range(13):
   u,v=polar(.874,j+5,24)
   star(GT,u,v,.024,.084,.01,4)
  for j in range(12):
   u,v=polar(.838,j,24);sparkle(u,v,.031,.073 if j%2 else .122,I if j%2 else MI)
 for j in range(8):
  u,v=polar(1.092,j,8)
  if abs(x+u)<.27:continue
  rosette(u,v,.017,.071,6,GT,MI if d==1 else CA,0)
 for j in range(2):
  group('orbit'+str(d)+'_'+str(j),'sky'+str(d),(0,0,.063))
  a=P if j==1 else -P
  arc(AB if d==-1 else MA,.569,.3,0,.093,a-P+.027,a+P-.027,.009,47)
  arc(G,.562,.019,.089,.012,a-P+.029,a+P-.029,.003,47)
  # Arrowhead follows the actual direction of travel on this side
  pts=[(x*(1 if j==1 else -1),y) for x,y in [(.345,.104),(.421,.159),(.499,.104),(.418,.259)]]
  shape(I,pts,.093,.016)
  a=P if j else -P
  line(G,[(.422*(j*2-1)*cos(t),.422*sin(t),.099) for t in [-.57+k*.047 for k in range(21)]],.013)
 at('sky'+str(d))
 gear(0,0,.071,.264,21)
 cyl(D,0,0,.096,.211,.086,.011,35)
 group('hub'+str(d),'sky'+str(d),(0,0,.179))
 badge(0,0,0,.204,RD if d==-1 else MA)
 rum(0 if d==-1 else 1,0,0,.031,.14,I)
 at('orrery')
 # Turned raceway with real interruptions at each shared station
 for r in [rrSun-.192,rrSun+.192]:
  for j in range(172):
   a=T*j/172;b=T*(j+1)/172
   if abs(hypot(d*2*centreSun+r*sin((a+b)/2),r*cos((a+b)/2))-rrSun)>.186:
    line(G,[(x+r*sin(t),r*cos(t),.08) for t in [a,b]],.018,7)
    line(B,[(x+r*sin(t),r*cos(t),.064) for t in [a,b]],.028,7)
 for k in range(8):
  if d==1 and k in [5,7]:continue
  u,v=crossing(d,k*pi/4)
  group('seat'+str(d)+'_'+str(k),'orrery',(u,v,.052))
  cyl(D,0,0,.006,.188,.031,.006,31)
  cyl([MD,E][int(d==1)] if abs(u)>.1 else I,0,0,.031,.17,.014,.004,34)
  wire(SA if d<0 else MI,0,0,.036,.181,.009,43)
  if abs(u)<.1:
   for side in sides:
    star(I,0,side*.322,.039,.099,.009,5,f=.59)
 at('orrery')
for k,num in enumerate('10011001022101'):
 d=-1 if k<8 else 1
 a=(k if k<8 else [0,1,2,3,4,6][k-8])*pi/4
 x,y=crossing(d,a)
 group('planet'+str(k),'orrery',(x,y,.231))
 m=[SA,VI,'shell'][int(num)]
 pearl(m,0,0,0,.159,.139,30)
 wire(G,0,0,0,.158,.011,39)
 wire(D,0,0,.105,.109,.01,33)
 cyl([RD,MA,UL][int(num)],0,0,.107,.11,.031,.009,33)
 if num=='2':star(I,0,0,.137,.092,.014,5,f=.52)
 else:rum(int(num),0,0,.137,.082,I)
# A concealed astronomical floodlight, raised on telescoping sections.
at('orrery')
cyl(D,0,0,.032,.284,.053,.016,62)
ring(G,0,0,.069,.274,.047,.029,.008,56)
for j in range(4):
 group('ram'+str(j),'orrery',(0,0,.069))
 r=.207-j*.032
 cyl(MA if j%2 else B,0,0,-.765,r,.815,.017,46)
 for z in [-.591,-.33,-.046,.034]:wire(G,0,0,z,r,.011,52)
 for k in range(8):
  x,y=polar(r,k,8)
  line(G,[(x,y,-.655),(x,y,.016)],.006)
group('lantern','orrery',(0,0,.017))
lathe(G,0,0,[(.121,-.029),(.194,.009),(.218,.053),(.216,.071),(.162,.08)],48)
for d in sides:
 post(d*.174,0,.05,.043,.205,UL,0)
 pearl(G,d*.177,0,.194,.051,n=14)
group('gimbal','lantern',(0,0,.191),(0,0,0))
pearl(AB,0,0,0,.152,.137,32)
wire(G,0,0,0,.151,.011,49)
group('objective','gimbal',(0,0,0),(-P,0,0))
lathe(B,0,0,[(.1,.086),(.11,.107),(.091,.149),(.112,.181),(.115,.209),(.089,.219)],39)
wire(G,0,0,.201,.119,.013,37)
pearl(FL,0,0,.216,.087,.033,24)
# Secured below the domed cap during transit
group('limb','lantern',(0,0,.0))
lathe(G,0,0,[(.189,-.078),(.244,-.063),(.258,-.032),(.222,.003)],42)
for j in range(12):
 a=T*j/12
 group('lotus'+str(j),'limb',(.235*sin(a),.235*cos(a),-.041),(0,0,-a))
 # nested petals fold along the stem until the lamp is fully raised.
 def pt(t,u):return (.059*sin(t*pi)**.59*u,.003+.02*sin(pi*t)+.012*u*u,-.003-.619*t)
 pts=[[pt(k/18,u/3) for u in range(-3,4)] for k in range(19)]
 geom(GT if j%2 else VI,[p for row in pts for p in row],[(a,b,c,d) for k in range(18) for t in range(6) for i in [7*k+t] for a,b,c,d in [(i,i+1,i+8,i+7),(i+7,i+8,i+1,i)]])
 for u in [-1,1]:line(G,[p[0 if u<0 else -1] for p in pts],.008)
 line(G,[v[3] for v in pts],.009)
group('sunstone','gimbal',(0,0,.111))
pearl(FL,0,0,.017,.096,.032,24)

