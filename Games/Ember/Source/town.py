# Front: the lamplighter's town, the punched ribbon and the music cabinet
MX=lambda c:-2.95+.6*c
MY=lambda r:1.25-.58*r
RX=lambda j:-2.85+.19*j
RY=lambda l:-1.0-.22*l
SX=lambda j:.75+.2*j
SY=lambda l:1.15-.22*l
at('north')
def cellp(i):return MX(i%5),MY(i//5)
# Town plate
box(D,-1.75,.38,.06,3.22,2.42,.05,.012,.1)
box('plum',-1.75,.38,.1,3.1,2.3,.03,.006,.08)
frame(G,-1.75,.38,.13,3.08,2.28,.016,.08)
edges=[tuple(e) for e in art['edges']]
for a,b in edges:
 (x0,y0),(x1,y1)=cellp(a),cellp(b)
 line('paper',[(x0,y0,.14),(x1,y1,.14)],.05,4)
 for t in [.3,.5,.7]:cyl('ochre',x0+(x1-x0)*t,y0+(y1-y0)*t,.13,.028,.03,.006,8)
for i in range(20):
 x,y=cellp(i);cyl('ochre',x,y,.13,.11,.035,.01,24);ring(G,x,y,.16,.11,.016,.012,.004,24)
# hedges where no lane runs between neighbours
for i in range(20):
 for j in [i+1,i+5]:
  if j>=20 or (j==i+1 and i%5==4):continue
  if (min(i,j),max(i,j)) in edges or [min(i,j),max(i,j)] in art['edges']:continue
  (x0,y0),(x1,y1)=cellp(i),cellp(j);mx,my=(x0+x1)/2,(y0+y1)/2
  if j==i+1:
   box('moss',mx,my,.13,.07,.44,.09,.02,.03)
   for k in range(4):pearl('moss',mx,my-.16+.107*k,.21,.045,.035,10)
  else:
   box('moss',mx,my,.13,.48,.07,.09,.02,.03)
   for k in range(4):pearl('moss',mx-.17+.113*k,my,.21,.045,.035,10)
# little houses fill the blocks between streets
random.seed(41)
for r in range(3):
 for c in range(4):
  x,y=(MX(c)+MX(c+1))/2,(MY(r)+MY(r+1))/2
  w=.11+.03*random.random();m=random.choice(['rust','ochre','plum','oak'])
  box(m,x,y-.05,.13,w*1.4,w*1.1,.06,.006)
  shape(D,[(x-w*.8,y+w*.5-.05),(x,y+w*1.25-.05),(x+w*.8,y+w*.5-.05)],.13,.065,.006)
  box('lamp',x,y-.07,.18,.03,.04,.012,.003)
# Home cottage at bottom-left and the street lamp at top-right
hx,hy=cellp(15)
shape('rust',[(hx-.3,hy-.24),(hx-.3,hy-.02),(hx-.36,hy-.02),(hx-.27,hy+.08),(hx-.18,hy-.02),(hx-.24,hy-.02),(hx-.24,hy-.24)],.17,.06,.008)
group('minilamp','north',(*cellp(4),.17))
cyl(K,.22,-.18,0,.025,.5,.005,10)
cyl(G,.22,-.18,0,.05,.04,.008,16)
lathe(D,.22,.32,[(.0,.0),(.07,.01),(.06,.11),(.08,.13),(.0,.17)],16)
cyl('lamp',.22,.32,.0,.045,.09,.008,12)
at('north')
# The lamplighter: a raised figure with ladder pole and top hat
group('man','north',(*cellp(15),.15))
cyl(D,0,0,0,.14,.04,.01,28);ring(G,0,0,.035,.14,.02,.012,.004,28)
def fig(m,pts,z,h):shape(m,[(u,v) for u,v in pts],z,h,.008)
fig('soot',[(-.07,-.13),(.07,-.13),(.05,.06),(-.05,.06)],.04,.06)
fig('plum',[(-.075,-.07),(.075,-.07),(.06,.08),(-.06,.08)],.06,.06)
cyl('paper',0,.115,.07,.042,.05,.01,16)
fig('soot',[(-.05,.15),(.05,.15),(.05,.17),(-.05,.17)],.06,.06)
fig('soot',[(-.033,.17),(.033,.17),(.033,.25),(-.033,.25)],.06,.06)
line(B,[(.07,-.13,.12),(.1,.28,.12)],.012,5)
lathe(B,.1,.3,[(.0,.12),(.025,.12),(.025,.15),(.0,.15)],10)
cyl('lamp',.1,.3,.1,.015,.03,.004,8)
at('north')
# Ribbon recorder
box(D,-1.62,-1.33,.06,3.2,1.06,.05,.012,.05)
box('paper',-1.62,-1.33,.11,2.82,.9,.02,.004)
for j in range(14):
 for l in range(4):cyl('stalk',RX(j),RY(l),.12,.012,.016,.002,8)
 if j%2==0:box(B,RX(j),-.84,.12,.012,.05,.01,0)
for l in range(4):
 line(B,[(RX(0)-.12,RY(l)-.11,.131),(RX(13)+.12,RY(l)-.11,.131)],.004,4) if l<3 else None
 for j in range(14):
  group('hole%d_%d'%(j,l),'north',(RX(j),RY(l),.13))
  cyl('soot',0,0,0,.055,.012,.003,14)
  at('north')
 button('btn%d'%l,'north',-3.27,RY(l),.1,.1,l)
 at('north')
for x in [-3.05,-.2]:
 cyl(B,x,-1.33,.1,.09,.12,.02,24)
 lathe(G,x,-1.33,[(.1,.12),(.11,.17),(.0,.19)],24)
 box(D,x,-1.33,.12,.12,.98,.06,.01)
group('needle','north',(RX(0),-.8,.14))
shape(G,[(-.05,.06),(.05,.06),(0,-.03)],0,.025,.005)
group('rewind','north',(-.2,-1.33,.31))
cyl(G,0,0,0,.05,.05,.01,16)
line(B,[(0,0,.04),(.22,.0,.04)],.03,8)
cyl(C,.22,0,.04,.035,.18,.01,12)
pearl(G,.22,0,.22,.04,None,12)
at('north')
# Music cabinet with a worn score and a four-tine comb
box(D,1.75,-.1,.06,3.3,3.5,.05,.012,.1)
box(W,1.75,-.1,.09,3.18,3.38,.03,.008,.08)
for x,w in [(.12,.08),(3.38,.08)]:box(D,x,-.1,.09,w,3.5,.5,.01)
for y in [1.62,-1.82]:box(D,1.75,y,.09,3.34,.08,.5,.01)
box('paper',1.95,.82,.12,2.9,1.06,.02,.004)
frame(G,1.95,.82,.14,2.94,1.1,.014,.03)
for l in range(4):
 arrow(.45,SY(l),.14,.075,l,G)
 for j in range(13):cyl('stalk',SX(j),SY(l),.13,.01,.012,.002,8)
worn=art['worn']
for j,d in enumerate(art['song']):
 if j in worn:
  for k in range(3):
   y=SY(random.random()*3)
   line('soot',[(SX(j)-.07,y,.142),(SX(j)+.06,y-.05-.1*random.random(),.142)],.005,4)
  continue
 pearl(G,SX(j),SY(d),.13,.055,.04,14)
# brass medallion: a lantern between two maple leaves
medallion(1.75,-.25,.12,.3,'plum')
maple('maple',1.2,-.25,.13,.18,.5);maple('birch',2.3,-.25,.13,.18,-.5)
shape(G,[(1.66,-.4),(1.84,-.4),(1.86,-.12),(1.75,-.02),(1.64,-.12)],.21,.03,.006)
cyl('lamp',1.75,-.2,.24,.035,.02,.005,12)
group('barrel','north',(.75,-1.33,.36),(H,0,0))
cyl(B,0,0,-.45,.17,.9,.02,32)
for k in [-.45,.42]:cyl(G,0,0,k,.19,.03,.008,32)
for k in range(24):
 a=k*T/24;u,v=.172*cos(a),.172*sin(a);pearl(G,u,v,-.36+.033*(k*7%24),.016,None,6)
at('north')
for l in range(4):
 group('tine%d'%l,'north',(2.25,RY(l),.33))
 box('tine',-.62,0,-.02,1.26-.06*l,.07,.03,.008)
 at('north')
box(D,2.45,-1.33,.12,.42,.9,.3,.02,.04)
for l in range(4):screw(2.45,RY(l),.42,.03)
group('lever','north',(3.0,-1.5,.2))
cyl(D,0,0,0,.09,.1,.015,20)
line(B,[(0,0,.1),(0,.55,.12)],.035,8)
pearl('maple',0,.58,.12,.075,None,16)
at('north')
# a tambour shutter rolls up into a hood when the wheels are right
box(D,1.75,1.72,.55,3.3,.34,.3,.03,.06)
frame(G,1.75,1.72,.71,3.24,.28,.012,.03)
for k in range(5):maple(['maple','birch','rust','maple','birch'][k],1.05+.35*k,1.72,.715,.1,k*.7,.008)
group('doorL','north',(1.75,1.55,.62))
n=24
for k in range(n):
 y=-(k+.5)*3.3/n
 box(D if k%2 else 'oak',0,y,0,3.12,3.3/n-.012,.06,.02,.04)
# a great maple inlaid across the slats
for k in range(3):
 maple(['maple','birch','rust'][k],(k-1)*.95,-1.25-.15*(k%2),.045,.4,k*.5-.5,.02)
for x in [-1.25,1.25]:oakleaf('ochre',x,-2.45,.045,.3,x*.4,.02)
group('clasp','doorL',(0,-3.18,.06))
box(B,0,0,0,.6,.09,.06,.015)
cyl('amber',0,0,.04,.05,.03,.006,12)
at('north')
for x in [.12,3.38]:box(D,x,-.1,.37,.1,3.5,.6,.012)

