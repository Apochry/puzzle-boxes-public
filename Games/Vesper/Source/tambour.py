# A miniature landscape painted across pairs of interlocking tambours.
# Coordinates are in the picture plane. Each piece of inlay is cut at every joint.
pitch=.148
def cut(poly,y,up):
 out=[]
 for u,v in zip(poly[-1:]+poly[:-1],poly):
  a=(u[1]-y)*up>=0;b=(v[1]-y)*up>=0
  if a!=b:out.append((u[0]+(y-u[1])*(v[0]-u[0])/(v[1]-u[1]),y))
  if b:out.append(v)
 return out
def paint(m,points,z):
 if max(p[1] for p in points)<bottom or min(p[1] for p in points)>top:return
 pts=cut(cut(points,bottom,1),top,-1)
 if len(pts)>2:shape(m,[(x,y-mid) for x,y in pts],z,.0045)
def brush(m,points,z,r):
 # Offset a stroke and clip the strip to the joint.
 if max(p[1] for p in points)<bottom-r or min(p[1] for p in points)>top+r:return
 left=[];right=[]
 for j,(x,y) in enumerate(points):
  a,b=points[max(0,j-1)];c,e=points[min(len(points)-1,j+1)]
  u,v=c-a,e-b;k=r/max(.0000001,sqrt(u*u+v*v))
  left.append((x-v*k,y+u*k));right.append((x+v*k,y-u*k))
 for j in range(len(left)-1):paint(m,[left[j],left[j+1],right[j+1],right[j]],z)
def disc(r,z,m,edge=None,x=0,y=0):
 p=[(x+r*sin(a*T/72),y+r*cos(a*T/72)) for a in range(73)]
 paint(m,p[:-1],z)
 if edge:brush(edge,p,z+.003,.011)
def sparkle(x,y,r,z,m=G,n=4,t=.333):
 paint(m,[(x+i,y+j) for k in range(n*2) for i,j in [polar(r*(t if k%2 else 1),k,2*n)]],z)
def archline(x,y,h,w):
 return [(x+w*a,y+h*b) for a,b in [(-.84,0),(-.84,.52),(-1,.52),(-1,.57),(-.85,.57),(-.992,.642),(-.92,.712),(-.67,.776),(-.22,.861),(0,.969),(.22,.861),(.67,.776),(.92,.712),(.992,.642),(.85,.57),(1,.57),(1,.52),(.84,.52),(.84,0)]]
def scenelet(d):
 warm=d<0
 # Sky reflected in distant hills
 for j in range(3):
  p=[(x, -.509-.147*j+.148*sin(3.76*x-1.33*j)+.052*cos(7.9*x+j)+.065*abs(x)) for i in range(75) for x in [(i/37-1)*2.576]]
  paint(([CA,MD,AB] if warm else [BL,UL,N])[j],p+[(2.576,-1.209),(-2.576,-1.209)],.021+j*.006)
  brush(GT,p,.025+j*.006,.011)
 for side in sides:
  # The two pleasure gardens, with roofs of gold
  for j,(x,b,h,w) in enumerate([(2.31,-.86,.98,.094),(2.03,-.79,.715,.181),(1.47,-.721,.827,.093),(1.199,-.684,.482,.112)]):
   u=x*side
   p=archline(u,b,h,w)
   paint(RD if warm else MA,p,.041)
   brush(G,p,.045,.008)
   for k in [-1,1]:
    a=u+k*w*.412
    paint(I,[(a+dx*w*.14,b+dy*h) for dx,dy in [(-1,.18),(-1,.38),(0,.431),(1,.38),(1,.18)]],.046)
   brush(GT,[(u,b+h*.9),(u,b+h*1.05)],.043,.009)
  for x,y,t in [(2.36,.533,.847),(1.23,.653,.515)]:
   p=path2([(side*(x-u*t),y+v*t) for u,v in [(0,0),(.179,.172),(.658,.615),(.856,.397),(1.028,.222),(.715,.014),(.658,.205),(.633,.312),(.8,.343),(.769,.22)]],14)
   brush(G,p,.031,.016)
   for j in range(5):
    a,b=p[j*3+2]
    for f in sides:
     u=-side*(.233 if f>0 else .067)*t;v=(.01 if f>0 else .24)*t
     def point(k,l):return (a+u*k+v*l,b+v*k-u*l)
     q=curve((a,b),point(.291,.289),point(.571,.162),point(1,.227),11)+curve(point(1,.227),point(.68,-.017),point(.38,-.218),(a,b),11)[1:-1]
     paint([SA,GT,I][(j+f)%3] if warm else [VI,MI,GT][(j+f)%3],q,.035)
  # scattered stars
  for i in range(14):
   x=side*(.86+(i*11%15)*.112);y=.06+.271*((7*i)%4)
   sparkle(x,y,.038+(i%3)*.024,.048,I if i%2 else G)
  for j in range(19):
   x=side*(.075+j*.131)
   sparkle(x,1.117,.036,.028,GT)
   sparkle(x,-1.117,.036,.038,GT)
 # The gilt cartouche of each key's setting
 disc(.928,.042,AB if warm else MA,GT)
 disc(.873,.048,RD if warm else UL,G)
 disc(.743,.052,AB if warm else N,G)
 for i in range(32):
  x,y=polar(.809,i,32)
  sparkle(x,y,.056,.056,SA if warm else MI,4,.45)
 disc(.651,.056,MD if warm else LA,G)
 if warm:
  for i in range(18):
   pts=[polar(r,i+f,18) for r,f in [(.241,-.451),(.42,-.2),(.594,.055),(.438,.231),(.24,.45)]]
   paint(G if i%2 else SA,pts,.061)
  disc(.332,.067,SA,I)
  sparkle(0,0,.294,.073,I,8,.621)
  disc(.105,.08,MD,G)
 else:
  pts=[(.519*cos(a),.519*sin(a)) for a in [.89+j*(T-1.78)/40 for j in range(41)]]
  pts+=[(.519*(.61+.782*cos(a)),.519*.782*sin(a)) for a in [1.546+j*3.19/37 for j in range(36,0,-1)]]
  paint(I,pts,.062)
  brush(G,pts+[pts[0]],.065,.019)
  sparkle(.304,.028,.233,.064,G,8,.535)
  disc(.081,.069,VI,I,.304,.028)
for d in sides:
 k='end'+str(d)
 at(k)
 # Projecting eaves hide the curved return. The lower and upper reels have separate mouths.
 for f in sides:
  plate(D,0,f*1.527,.007,5.574,.412,.779,.058,.018)
  plate(B,0,f*1.527,.761,5.61,.404,.06,.067,.011)
  plate(RD,0,f*1.535,.802,5.532,.307,.041,.056)
  for u in sides:
   plate(G,0,f*1.531+u*.151,.827,5.536,.042,.034,.02)
   plate(G,0,f*1.531+u*.174,.017,5.628,.036,.748,.017)
  filigree(0,f*1.53,.842,5.101,19,.112,GT,MI if d>0 else CA,0)
  plate(W,f*2.682,0,-.01,.229,2.712,.801,.048,.014)
  plate(B,f*2.677,0,.767,.246,2.696,.038,.042,.006)
  plate(MA,f*2.684,0,.799,.151,2.69,.024,.039)
  for j in range(-4,5):
   stud(f*2.682,j*.291,.821,.041)
   diamond(G,f*2.682,j*.291+.145,.822,.041,.068)
 for j in range(18):
  mid=(j-8.5)*pitch;bottom=mid-.0725;top=mid+.0725
  group('tambour'+str(d)+'_'+str(j),k,(0,mid,.686))
  box(D,0,0,-.029,5.233,pitch-.001,.043,.004)
  box(ON,0,(1 if mid<0 else -1)*.066,-.035,5.224,.044,.011,.002)
  box((RD if d<0 else N),0,0,.007,5.201,.146,.013,.002)
  scenelet(d)
  for f in sides:
   box(G,f*2.503,0,.046,.029,.143,.009,.002)
   diamond(GT,f*2.439,0,.046,.036,.059)

 # The projecting ends match the blind arcades on the front.
 at('tower'+str(d))
 for q in sides:
  post(1.366*d,2.803*q,1.332,.113,2.659,MA)
  for z in [1.223,4.124]:
   plate(B,1.229*d,2.744*q,z,.552,.266,.109,.062,.013)
   plate(G,1.241*d,2.758*q,z+.041,.562,.286,.035,.076,.009)
  for h in [1.419,3.903]:
   plate(B,1.301*d,2.77*q,h,.354,.143,.068,.039,.009)
  for j in range(8):
   y=2.791*q;z=1.471+j*.33
   cyl(G,1.138*d,y,z,.062,.227,.012,18)
   cyl(E,1.138*d,y,z+.035,.064,.154,.009,18)
   pearl(SA,1.138*d,y,z+.253,.033,n=9)
 plate(G,d*1.295,0,4.404,.536,5.622,.049,.083,.012)
 plate(B,d*1.282,0,4.445,.506,5.584,.032,.083,.007)
 plate(MA,d*1.272,0,4.47,.443,5.539,.032,.049,.007)
 for j in range(-7,8):
  y=j*.356;x=d*1.279
  wire(G,x,y,4.511,.127,.009,29)
  rosette(x,y,4.505,.117,8,GT,CA if d<0 else MI,0)
  for u in sides:diamond(GT,x+.134*u,y+.169,4.505,.038,.067)
 for j in sides:
  plate(G,1.283*d+j*.186,0,4.501,.019,5.41,.015,.008,.002)
