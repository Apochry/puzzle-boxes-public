# The two screens. The line of the fish is drawn in sections along a bent spine.
face('rear','case',pi,2.28,2.133)
plate(W,0,0,.003,7.151,2.803,.051,.107,.011)
plate(N,0,0,.041,7.004,2.719,.036,.053,.009)
for s in [-1,1]:
 y=1.364*s
 plate(D,0,y,.042,7.182,.124,.464,.046,.014)
 plate(B,0,y,.499,7.186,.081,.022,.039,.008)
 for t in [-1,1]:
  dash(G,t*3.493,y,t*3.454,y,.523,.013)
  screw(t*3.523,y,.522,.038)
 plate(INK,s*3.496,0,.034,.151,2.683,.22,.047,.011)
# Stud coordinates are in the individual screen's space
lacing=[[(.911,.403),(.263,.832),(-.592,.323),(-1.3,-.123),(-.239,-.817),(.617,-.402),(1.283,-.836),(-1.318,.742),(.028,-.123),(1.346,.045)],
 [(-.911,-.403),(-1.274,.376),(-.509,.859),(.241,.259),(1.274,.827),(.988,-.108),(.446,-.827),(-.217,-.458),(1.328,-.847),(.089,.851)]]
coloradd('thread','80f2cd',.2,.2)
def koi(index):
 # Face in opposite directions
 s=1 if index==0 else -1
 def pos(x,y):return (s*x,s*y)
 def mid(t):
  return spline([(0,1.199,.247,.009),(.039,1.157,.276,.093),(.107,.975,.346,.189),(.21,.744,.361,.264),(.33,.481,.283,.297),(.474,.171,.03,.279),(.61,-.22,-.248,.202),(.766,-.546,-.354,.111),(.872,-.802,-.339,.089),(1,-1.062,-.194,.027)],t)
 def point(t,d):
  x,y,w=mid(t)
  xx,yy=mid(t+.007)[:2];u,v=mid(t-.007)[:2];a=atan2(xx-u,v-yy)
  return pos(x+d*w*cos(a),y+d*w*sin(a))
 def strand(m,pts,w=.009,z=.026):
  band(m,[pos(*p) for p in pts],z,w,6,17)
 def fill(m,left,right,z):
  a=curve(*left,24)+curve(*right,24)[1:-1]
  shape(m,[pos(*p) for p in a],z,.009)
 # Forked caudal veil with chasing through each streamer
 for j in range(2):
  pts=[(-.856,-.348),(-1.306,-.255),(-1.451,.102),(-1.476,.428)] if j==0 else [(-.884,-.296),(-1.077,-.178),(-1.216,.215),(-.897,.633)]
  other=[(-1.476,.428),(-1.358,.198),(-1.119,.086),(-.856,-.348)] if j==0 else [(-.897,.633),(-.839,.335),(-.867,.074),(-.884,-.296)]
  fill('peach' if not index else Z,pts,other,.024)
  strand(AU,pts+other[1:],.009,.035)
  for k in range(1,5):strand(G,[(a+(c-a)*k/5,b+(d-b)*k/5) for (a,b),(c,d) in zip(pts,other[::-1])],.005,.037)
 for j in range(2):
  pts=[(.732,.453),(.494,.588),(.17,.486),(-.004,.777)] if j==0 else [(.721,.179),(.584,-.203),(.356,-.338),(.417,-.61)]
  other=[(-.004,.777),(.677,.689),(.739,.563),(.732,.453)] if j==0 else [(.417,-.61),(.818,-.433),(.816,-.111),(.721,.179)]
  fill(NA if index else Y,pts,other,.034)
  strand(G,pts+other[1:],.011,.044)
  for k in range(1,6):strand(AU,[(a+(c-a)*k/6,b+(d-b)*k/6) for (a,b),(c,d) in zip(pts,other[::-1])],.005,.046)
 shape(NA if index else 'peach',[point(t/58,d) for d in [1,-1] for t in (range(59) if d==1 else range(58,-1,-1))],.043,.019)
 for d in [-1,1]:
  trace(G,[point(k/64,d) for k in range(65)],.063,.012)
  strand(G,[(1.082,.23),(1.474,.274),(1.377,.72),(1.549,.744)] if d>0 else [(1.145,.201),(1.284,.162),(1.278,-.068),(.947,-.101)],.008,.064)

 # Individually enamelled scales arranged in drifting islands of colour
 for k in range(18):
  t=.227+k*.039
  for j in range(-3,4):
   frac=j*.273
   u=t+.019*(j%2)
   a=point(u,frac);b=point(u+.036,frac)
   tilt=atan2(b[1]-a[1],b[0]-a[0])
   r=mid(u)[2]
   m=[Y,VS,'peach',NA][(k//3+j//3+6)%4] if index==0 else [Z,I,NA,'mica'][((k+3)//4+j//3)%4]
   if abs(.3*sin(k)+cos(.751*k+j*.52))<.477:m=Y if index else NA
   ellipse(m,*a,.068-.002*(k%2),.061 if k<12 else .049,r*.169,.012,tilt,11,5)
   trace(AU,[(a[0]+x,a[1]+y) for i in range(8) for x,y in [radial((.058 if k<12 else .049)*cos(i*.364-1.28),r*.173*sin(i*.364-1.28),tilt)]],.079,.004,4)
 trace(G,[point(.163+.064*(1-d*d),d) for j in range(23) for d in [j/11-1]],.084,.012)

for j in range(2):
 parent='screen'+str(j)
 group(parent,'rear',((j-.5)*3.492,0,.374))
 plate(W,0,0,-.059,3.487,2.592,.098,.074,.009)
 rim(B,0,0,.02,3.485,2.595,.037,.086,.049,.009)
 plate('sea' if j==1 else O,0,0,.006,3.384,2.486,.038,.043,.009)
 contour(G,0,0,.052,3.342,2.418,.127,.009)
 group('pond'+str(j),parent,(0,0,.036))
 for i in range(5):
  x=1.233*sin(i*1.643);y=.813*cos(i*7.915)
  for k in range(4):
   r=.238+.044*k
   bridge('azure' if k%3 else TQ,x,y,.009,r,i*2,i*2+4.921,.006,29,5)
 for i in range(34):
  x=1.535*sin(i*8.131);y=1.051*cos(i*2.792)
  if i%7==0:sparkle(x,y,.011,.055)
  else:pearl(B,x,y,.013,.014,.007,8)
 for i in range(3):
  s=1 if not j else -1
  x=s*(-1.44+.182*i);y=s*(-.827-.063*i)
  path=curve((x,y),(x-.149*s,y+.12*s),(x-.023*s,y+.37*s),(x+.086*s,y+.431*s),18)
  foliage(AU,path,.016,.027,.01,None)
  ellipse('weed',x,y,.013,.151,.081,.014,0,16,6)
 for x,y,r in [(-1.056,-.769,.18),(-1.326,-.701,.117),(1.296,.904,.119),(-.556,.889,.108)]:
  x*=s;y*=s
  ellipse('weed',x,y,.02,r*.966,r*.498,.021,.085,20,8)
  for k in range(7):
   a=1.81*(k-3)/3
   ellipse(NA if k%2 else 'peach',x+r*.42*sin(a),y+r*(.44*cos(a)+.143),.044+.002*k,r*.113,r*.528,.015,-a,12,6)
  pearl(G,x,y+.222*r,.063,.032,.016,14)
 koi(j)
 for s in [-1,1]:
  for t in [-1,1]:screw(1.666*s,1.184*t,.018,.041)
 # Inlaid pearls and two concealed paths
 for i,(x,y) in enumerate(lacing[j]):
  at('pond'+str(j))
  cyl(B,x,y,.004,.094,.092,.012,28)
  wire(G,x,y,.096,.082,.011,28)
  if not i:wire('glass',x,y,.082,.121,.012,32)
  group('dot%d_%d'%(j,i),part,(x,y,.094))
  pearl(NA,0,0,.009,.071,.049,18)
  if i<6+j and i>0:
   x1,y1=lacing[j][i-1];dx,dy=x-x1,y-y1
   def pave(m):
    def a(t,s=0):return (x1+(dx*t-dy*s),y1+(dy*t+dx*s))
    u=.094/hypot(dx,dy)
    trace(m,[a(u),a(1-u)],.122,.009,7)
    trace(m,[a(.47,.068),a(.563),a(.47,-.068)],.121,.016,7)
   group('veil%d_%d'%(j,i),'pond'+str(j))
   pave('azoth')
   group('silk%d_%d'%(j,i),'pond'+str(j))
   pave('thread')

