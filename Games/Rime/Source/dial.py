def roman(n,x,y,z,h,a=0,m=I):
 s=['','I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII'][n]
 width=sum(.333 if k=='I' else .835 for k in s)
 u=-width/2
 def p(u,v):return (x+h*(u*cos(a)-v*sin(a)),y+h*(u*sin(a)+v*cos(a)),z)
 for k in s:
  w=.333 if k=='I' else .835
  c=u+w/2
  strokes={'I':[(0,.5,0,-.5),(-.121,.5,.121,.5),(-.121,-.5,.121,-.5)],'X':[(-.307,.5,.307,-.5),(.307,.5,-.307,-.5)],'V':[(-.312,.5,0,-.5),(0,-.5,.312,.5)]}[k]
  for l,t,r,b in strokes:line(m,[p(c+l,t),p(c+r,b)],h*.053,6)
  u+=w
def handle(parent,name,x,y,z,d=1):
 group(name,parent,(x,y,z))
 for i in [-1,1]:
  cyl(B,i*.398,0,0,.119,.185,.018)
  wire(G,i*.398,0,.066,.12,.017,36)
 line(G,[(-.4,0,.15),(-.37,0,.244),(.37,0,.244),(.4,0,.15)],.067,12)
 for i in range(11):line(B,[(-.295+i*.055,0,.246),(-.27+i*.055,0,.246)],.084,12)
def scrollwork(d,x,y,z,k):
 for j in [-1,1]:
  f=lambda u,v:(x+u*k*d,y+v*k*j)
  a=curve(f(-1.16,.026),f(-.76,.85),f(.71,.159),f(.768,1.149),25)
  a+=curve(f(.768,1.149),f(.829,1.734),f(-.18,1.475),f(.377,1.036),24)[1:]
  a+=curve(f(.377,1.036),f(.781,.879),f(.603,1.447),f(.464,1.207),20)[1:]
  ribbon(G,a,z,lambda t:k*(.038+.018*sin(pi*2*t)),k*.023)
  for i in range(4):
   p=a[4+i*4]
   foliage(*p,z+.019,(-.165+i*.148)*k*d,.417*j*k,.078*k,'strand')
  for i in range(4):
   p=a[4+i*4];pearl(G,p[0]+.083*d*k,p[1]-.116*j*k,z+.012,.045*k,None,14)
def crest(t,x,y,z,r):
 if t==0:snow(x,y,z,r,'snow')
 if t==1:
  for j in range(8):
   a,b=polar(r*.711,j,8);line('amber',[(x+a,y+b,z),(x+a*1.387,y+b*1.387,z)],r*.062)
  pearl('amber',x,y,z,r*.513,r*.149,20)
 if t==2:
  # tapered silver crescent
  ribbon('shell',[(x+r*(.777*cos(a)+.069),y+r*.799*sin(a)) for a in np.linspace(1.016,T-1.016,41)],z+.009,lambda t:r*(.017+.231*sin(pi*t)**.821),.016)
clockm=['ice','amber','rose']
at('wing0')
for d in [-1,1]:
 x=3.058*d
 scrollwork(d,x,2.055,.389,1.074)
 scenery(x,1.606,.39,1.835,.701)
 for j in range(7):
  u=(j-3)*.203
  star(G,x+u,2.462+.232*sin(j*2.61),.401,.039,.018)
 for j in [-1,1]:
  sprig(d*1.654,2.065+j*1.676,.389,d*1.383,0,.722)
  for i in range(4):
   a,b=polar(.234,i,4)
   lozenge(E,d*2.43+a,2.065+j*1.112+b,.373,.106,.096)
 group('clasp'+str((d+1)//2),'wing0',(d*3.526,3.473,.388))
 cyl(B,0,0,0,.294,.09,.021)
 ring(G,0,0,.08,.29,.061,.063)
 cyl(E,0,0,.095,.236,.036)
 snow(0,0,.147,.201,G)
 mount('ice',0,0,.133,.094)
 at('wing0')
group('clock','wing0',(0,2.065,.372))
lathe(B,0,0,[(2.083,0),(2.093,.041),(2.038,.089),(2.034,.145),(2.015,.173)],144)
cyl('black',0,0,.166,1.998,.039,.009,144)
for r in [2.054,1.985,1.754,1.299,.859,.42]:wire(G,0,0,.211 if r<2 else .091,r,.021,144)
ticks(B,0,0,.209,1.978,120,.017,.061,.029,10)
for i in range(12):
 x,y=polar(1.859,i,12);roman(i or 12,x,y,.238,.125,-i*T/12)
for i,r in enumerate([.64,1.079,1.523]):
 group('dial'+str(i),'clock',(0,0,.211))
 ring([E,'garnet','ocean'][i],0,0,0,r+.193,.386,.058,.012,132)
 for a in [-1,1]:wire(B,0,0,.059,r+a*.168,.009,120)
 for j in range(1,12):
  x,y=polar(r,j,12)
  if i==0:star(G,x,y,.059,.066,.017,4,j/3)
  else:
   for k in [-1,1]:
    a=j*T/12;u,v=polar(r+k*.097,j,12)
    shape(B,[(x-.116*cos(a),y+.116*sin(a)),(x+.116*cos(a),y-.116*sin(a)),(u,v)],.057,.024,.007)
   pearl(G,x,y,.079,.031,.019,10)
 mount(clockm[i],0,r,.041,.174)
 crest(i,0,r,.203,.114)
 shape(G,[(-.076,r+.137),(.076,r+.137),(0,r+.232)],.085,.027,.009)
 group('index'+str(i),'clock',(0,r,0))
 at('wing0')
 # repeating motifs give each ring its own winding stud
 x=[-2.981,0,2.981][i];y=.94
 if i!=1:
  group('seal'+str(i),'wing0',(x,y,.392))
  cyl(D,0,0,0,.324,.065);cyl(E,0,0,.06,.271,.023);wire(G,0,0,.094,.277,.024,52)
  crest(i,0,0,.106,.204)
group('boss','clock',(0,0,.21))
gear(0,0,0,.363,24)
mount(R,0,0,.073,.211)
crest(1,0,0,.26,.135)
# White XII peaking over the dial and the catch in the bezel
at('clock')
for i in range(12):
 x,y=polar(2.026,i,12);pearl('lamp' if i==0 else G,x,y,.175,.046,.056,16)
for j in [1,3]:
 parent='wing'+str(j)
 at(parent)
 for d in [-1,1]:
  sprig(d*1.838,.457,.393,0,1.5,.945)
  sprig(d*1.838,3.642,.393,0,-1.5,.945)
  for k in [0,1]:
   x=d*2.314;y=.411+3.266*k;mount(E,x,y,.373,.164);screw(x,y,.543)
  for i in range(4):
   u,v=polar(1.544,i,4);pearl(B,u,2.068+v,.412,.071)
 cyl(B,0,2.065,.364,1.632,.142,.033,100)
 cyl(E,0,2.065,.483,1.565,.049,.013,96)
 for r in [1.57,1.442,1.322]:wire(G,0,2.065,.536,r,.019,104)
 ticks(B,0,2.065,.54,1.43,96,.021,.097,.018,4)
 scenery(0,1.527,.54,2.234,1.219)
 arc(G,0,2.065,.54,1.233,0,pi,.014)
 for i in range(13):
  a,b=polar(1.138,i-6,25);star('shell',a,b+2.065,.584,.062,.011)
 crest(0 if j==1 else 1,0,2.992,.574,.209)
 handle(parent,'knob'+str(j),0,1.126,.54)

