# Four stellar clocks. A continuous painted tambour passes into the back of the case.
group('lower','case')
for s in [-1,1]:
 x=s*2.73
 plate(W,x,0,1.353,1.777,3.576,1.057,.027,.013)
 plate(B,x,0,2.394,1.775,3.572,.082,.062,.019)
 plate(LV,x,0,2.463,1.767,3.558,.065,.069,.011)
 contour(AU,x,0,2.526,1.68,3.465,.115,.011)
 # brass tracks overlap the ends of each slat
 plate(B,s*1.869,-.584,2.533,.101,2.256,.063,.023,.009)
 plate(N,s*1.855,-.592,2.591,.048,2.222,.017,.016,.004)
 for j in range(6):stud(1.854*s,-1.534+.38*j,2.607,.019)
 # Folded gussets behind the dials
 for a in [0,1]:
  y=(.5-a)*1.597
  xc=s*2.67
  idx=(1 if s==1 else 0)+a*2
  for t in [-1,1]:
   sparkle(xc+t*.586,y-.577,2.529,.058,AU)
   star(G,xc+t*.59,y+.561,2.533,.064,.011,6)
  cyl(D,xc,y,2.51,.747,.049,.009,80)
  ring(B,xc,y,2.551,.724,.112,.031,.005,76)
  wire(G,xc,y,2.584,.709,.011,72)
  ticksat(xc,y,2.579,.682,64,.012,.072,.009,8)
  cyl(N,xc,y,2.556,.614,.026,.008,72)
  for j in range(8):
   dx,dy=polar(.534,j,8)
   star(AU,xc+dx,y+dy,2.582,.069,.009,4)
   pearl(NA,xc+dx,y+dy,2.596,.022,.017,10)
  cyl(B,xc,y,2.58,.304,.023,.006,44)
  cyl(O,xc,y,2.599,.278,.023,.006,44)
  token(idx,xc,y,2.626,.211,NA)
  group('star'+str(idx),'lower',(xc,y,2.581))
  ring(B,0,0,0,.452,.143,.034,.007,60)
  ring(E,0,0,.027,.439,.113,.017,.004,64)
  for k in range(24):
   if min(k,24-k)<2:continue
   u,v=polar(.388,k,24)
   box(G,u,v,.043,.026,.059 if k%3==0 else .032,.018,.004,.007,-k*T/24)
  shape(G,[(-.093,.371),(.093,.371),(0,.589)],.039,.023,.005)
  pearl('glass',0,.413,.061,.042,.023,14)
  at('lower')
# Drum and housing. The slot follows both sides of the mechanism.
group('roller','lower',(-1.837,1.04,1.974),(0,P,0))
cyl(W,0,0,0,.444,3.674,.009,68)
for k in [0,1]:
 cyl(B,0,0,.037+k*3.512,.457,.089,.016,64)
at('lower')
plate(D,0,1.149,2.55,3.794,1.254,.06,.084,.012)
plate(N,0,1.146,2.6,3.699,1.197,.036,.076,.011)
contour(G,0,1.149,2.635,3.581,1.066,.101,.009)
cloud(-.947,1.361,2.638,.76,AU)
cloud(.947,.993,2.638,.779,AU,-1)
# The phase motif is shared with the reverse of the gilt moon
cyl(G,0,1.129,2.63,.429,.019,.006)
cyl('tsuki',0,1.129,2.648,.399,.014,.004)
cyl(N,.122,1.162,2.66,.309,.017,.004)
sparkle(.119,1.162,2.677,.168,Z)
for j in range(8):
 x=(-1 if j%2==0 else 1)*(.589+.263*(j//2));y=1.173+.304*sin(3.484*j)
 sparkle(x,y,2.658,.054)
# Bottom sill
at('lower')
plate(B,0,-1.696,2.375,3.78,.164,.17,.034,.009)
for s in [-1,1]:
 for i in range(5):
  x=s*(.243+i*.303)
  shape(AU,[(x+.117,-1.694),(x,-1.654),(x-.117,-1.694),(x,-1.736)],2.545,.007)
for i in range(18):
 y=1.04-.147*(i+.5)
 group('reed'+str(i),'lower',(0,y,2.47))
 # The flexible bronze backing bridges every seam of the shutter.
 box(D,0,0,-.027,3.682,.135,.053,.004,.008)
 box(B,0,0,-.004,3.653,.147,.014,.003,.005)
 box(W if i%2==0 else VS,0,0,.011,3.611,.137,.019,.004,.009)
 for s in [-1,1]:
  x=1.679*s
  box(G,x,0,.027,.059,.125,.008,.002)
  for u in [-1,1]:stud(1.54*s,.022*u,.03,.011)
 if i==17:
  plate(B,0,0,.03,1.743,.126,.029,.05,.007)
  for k in range(25):dash(N,k*.058-.697,-.043,k*.058-.697,.043,.06,.009)


# A moon jelly cut into all the slats of the tambour. Each piece is a separate
# inlay, clipped to the veneer width, including on the reverse of the roller.
def marine(m,pts,h):
 for tri in tessellate_polygon([[Vector((x,y,0)) for x,y in pts]]):
  q=[pts[k] for k in tri]
  top,bottom=max(y for x,y in q),min(y for x,y in q)
  for j in range(17):
   yc=1.04-.147*(j+.5)
   if top<yc-.068 or bottom>yc+.068:continue
   piece=trim(trim(q,0,1,yc-.068),0,-1,-yc-.068)
   if len(piece)<3:continue
   if abs(sum(x*b-y*a for (x,y),(a,b) in zip(piece,piece[1:]+piece[:1])))<1e-9:continue
   at('reed'+str(j))
   shape(m,[(x,y-yc) for x,y in piece],.029,.002+h*.002)
def penline(m,line,w,h,fade=0):
 l=[];r=[]
 for i,(x,y) in enumerate(line):
  x0,y0=line[max(0,i-1)];x1,y1=line[min(len(line)-1,i+1)]
  k=w*(1-fade*i/(len(line)-1))/max(1e-7,hypot(x1-x0,y1-y0))
  l.append((x+(y1-y0)*k,y-(x1-x0)*k))
  r.append((x-(y1-y0)*k,y+(x1-x0)*k))
 marine(m,l+r[::-1],h)
def drop(m,x,y,r,h,n=16):
 marine(m,[(x+r*cos(i*T/n),y+r*sin(i*T/n)) for i in range(n)],h)
def jelly(cx,cy,sc):
 def point(x,y):
  return cx+sc*(x+.257*y),cy+sc*y
 def arch(r,height,n=48):
  return [point(r*cos(a),height*sin(a)-.047*cos(6*a)) for i in range(n+1) for a in [i*pi/n]]
 for j in range(-5,6):
  a=.261*j
  end=1.253-.249*abs(a)-.127*sin(j*4.2)
  pts=[point(.109*j+(.077+.079*u)*sin(7.167*u+2.02*a)+.083*u,-u*end) for i in range(41) for u in [i/40]]
  penline([G,'mica',TQ,Z][j%4],pts,sc*(.023 if j%2 else .009),2 if j%2 else 1,.892)
  if j%2:
   for k in [18,23,28,33,38]:
    x,y=pts[k];drop(G,x,y,.015*sc,3,10)
 for k in range(3):
  q=[point(.659*cos(a),-.073+.041*cos(6*a)-.089*k*sin(a)) for i in range(45) for a in [pi*i/44]]
  penline([G,Z,B][k],q,.009*sc,2)
 base=[point(.663*cos(a),-.067+.043*cos(6*a)) for i in range(49) for a in [pi*i/48]]
 marine(DP,arch(.68,.569)+base[::-1],3)
 penline(AU,arch(.683,.569),.017*sc,4)
 for j in range(-3,4):
  f=j/3
  q=curve(point(.038*f,.516),point(.613*f,.455),point(.652*f,.228),point(.573*f,-.072+.048*cos(j*pi)),18)
  penline(['swell','mica',Z][j%3],q,.016*sc,4,.55)
  if j!=3:
   x,y=point(.571*(f+.166),.084+.143*(1-abs(f+.166)))
   drop(AU,x,y,.032*sc,5)
   drop(NA,x,y,.018*sc,6)
 penline(Z,arch(.626,.494),.008*sc,5)
 penline(G,base,.019*sc,6)
 for j in range(-4,5):
  x,y=point(.122*j,.373-.168*(j/4)**2)
  drop('mica',x,y,.014*sc,6,10)
jelly(.024,-.173,.932)
jelly(1.153,-.713,.466)
jelly(-1.054,-.384,.418)
for j in range(2):
 for k in range(22):
  x=(-1 if j else 1)*(1.348+.073*sin(k*3.113)+.079*cos(k*.852));y=-1.381+k*.082
  r=.012+.015*(.5+.5*sin(k*2.334+j))
  drop(AU,x,y,r,1,10)
  if k%3==0:drop(Z,x,y,r*.563,2,10)

