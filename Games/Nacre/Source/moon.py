# The horizon, a gilt moon and the navigator's star atlas
coloradd('azoth','77ffed',.21,.19)
coloradd('rays','ffd17a',.31,.215)
group('moon','lid',(-.723,1.447,2.098),(P,0,0))
cyl(D,0,0,-.126,1.411,.232,.033,144)
ring(B,0,0,-.113,1.472,.139,.229,.019,144)
for z in [.051,-.068]:wire(G,0,0,z,1.467,.014,136,8)
for r,t in [(1.599,.023),(1.545,.017),(1.482,.016)]:
 wire(G,0,0,-.003,r,t,164,10)
for j in range(72):
 a=j*T/72
 x,y=polar(1.531,j,72)
 box(B,x,y,-.014,.019 if j%3 else .042,.16 if j%3==0 else .073,.033,.005,.005,-a)
 if j%3==0:pearl(G,x,y,.018,.038,.031,14)
ring(O,0,0,.097,1.427,.136,.036,.007,144)
for z,r in [(.127,1.433),(.137,1.314),(.149,1.19)]:wire(G,0,0,z,r,.018,136,8)
ticks(G,0,0,.132,1.352,144,.012,.079,.012,3)
cyl(B,0,0,.097,1.316,.047,.007,144)
cyl('tsuki',0,0,.13,1.275,.04,.011,144)
ring('rays',0,0,.163,1.152,.038,.015,.003,124)
for i in range(42):
 x,y=polar(1.242,i,42)
 box(AU,x,y,.168,.014,.061,.007,.002,.006,-T*i/42)
for i in range(7):
 x,y=polar(1.374,i-3,18)
 cyl(B,x,y,.119,.121,.045,.008,40)
 cyl(N,x,y,.164,.101,.023,.006,36)
 wire(G,x,y,.181,.107,.011,40,8)
 # Inlaid phases with a curved terminator
 f=i/3-1
 shape('tsuki',[(x+cos(u)*.083*(1 if cos(u)*f<0 else (1-abs(f)*1.79)),y+sin(u)*.083) for j in range(48) for u in [j*T/48]],.183,.009)
for x,y,s in [(-.756,.396,.583),(.77,-.282,.535),(.273,-.467,.36)]:
 cloud(x,y,.171,s,'rays')
for x,y,s,a in [(.428,.523,.141,.37),(.678,.734,.082,-.18),(.657,.312,.063,.57)]:
 bird(x,y,.175,s,B,a)
for i in range(3):
 x,y=polar(.79,i-1,7)
 sparkle(x,y,.177,.037,NA)
# Two clouds of beaten gold extend past the bright rim on thin stems.
for s in [-1,1]:
 offset=1.45*s
 y=.302 if s==-1 else -.263
 for j in range(2):
  h=y-.15*j
  plate(B,offset+s*(.159-.39*j),h,.097,1.813-j*.253,.071,.127,.033,.006)
  plate(G,offset+s*(.159-.39*j),h,.216,1.813-j*.253,.042,.014,.02,.002)
 cloud(offset+s*.373,y+.058,.226,.813,AU,s)
 cloud(offset-s*.258,y-.102,.23,.556,G,s)
 for j in range(6):
  stud(offset+s*(.202+j*.102),y,.232,.018)
# Foot brackets
at('lid')
for x in [-1.523,.077]:
 plate(D,x,1.447,.644,.466,.771,.099,.101,.016)
 plate(B,x,1.447,.716,.391,.606,.097,.146,.023)
 cyl(B,x,1.447,.802,.124,.369,.013,32)
 for z in [.829,.893,1.004]:wire(G,x,1.447,z,.124,.013,40)
group('atlas','moon',(0,0,-.137),(0,pi,0))
cyl(O,0,0,-.037,1.409,.049,.016,128)
for r,m,w in [(1.433,G,.019),(1.349,B,.012),(1.277,G,.009)]:wire(m,0,0,.017,r,w,120)
ticks(B,0,0,.011,1.38,120,.011,.062,.009,5)
for j in range(4):
 x,y=polar(1.171,j,4)
 sparkle(x,y,.011,.104)
 if j==0:pearl('fire',x,y,.032,.035,.026,12)
for i in range(2):
 dx,dy=polar(1.077,i,4)
 dash(B,-dx,-dy,dx,dy,.012,.006)
def token(i,x,y,z,r,m=G):
 if i==0:scallop(x,y,z,r,m)
 if i==1:
  for j in range(7):
   a=T*j/7;u,v=polar(r*.469,j,7)
   ellipse(m,x+u,y+v,z,r*.216,r*.404,r*.063,-a,14,8)
  pearl('fire',x,y,z+r*.063,r*.218,r*.107,14)
 if i==2:
  # A three-feathered arrow fletching
  for s in [-1,1]:
   for j in range(3):
    poly(m,[(x+u*r*s,y+(v-.393*j)*r) for u,v in [(.049,.294),(.627,.881),(.627,.583),(.049,.003)]],z,.014,.002)
  dash(G,x,y-r*.849,x,y+.39*r,z+.007,r*.054)
 if i==3:
  for j in range(3):
   a=(j-1)*.749
   pts=curve(*[(x+u,y+v) for dx,dy in [(0,-.523),(.179,.119),(.117,.234),(0,.993)] for u,v in [radial(dx*r,(dy+.523)*r*(.84 if j!=1 else 1),a)]],16)
   pts=[(u,v-r*.52) for u,v in pts]
   foliage(m,pts,z,r*.209,.013,None)
  ellipse(G,x,y-.574*r,z,r*.377,r*.189,.021,0,14,8)
# 8 compass points per station. The navigators' paint appears under polarised glass.
guides=[3,6,1,5]
for j in range(4):
 x=(j%2-.5)*1.022;y=(.5-j//2)*1.022
 cyl(N,x,y,.012,.479,.027,.008,64)
 wire(B,x,y,.038,.453,.009,60)
 wire(G,x,y,.041,.271,.006,52)
 token(j,x,y,.047,.189,NA)
 for k in range(8):
  dx,dy=polar(.354,k,8)
  star(AU,x+dx,y+dy,.039,.042,.011,4,k)
  pearl(NA,x+dx,y+dy,.052,.016,.012,9)
  if k==guides[j]:
   sparkle(x+dx,y+dy,.064,.11,'azoth')
   wire('azoth',x+dx,y+dy,.058,.079,.006,25)
   line('azoth',[(x+dx*.53,y+dy*.53,.058),(x+dx,y+dy,.058)],.014,6)
   continue
  for w in range(2):
   u,v=polar(.328+.103*sin(w+k*5.64),k+.34+w*.23,8)
   pearl('mica',x+u,y+v,.041,.009,.009,8)
crest(0,0,.041,.136)

