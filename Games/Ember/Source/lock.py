# Rear: three numbered wheels behind a copper window, flanked by autumn trees
at('rear')
box(D,0,-.2,.06,2.6,1.6,.06,.012,.08)
box('soot',0,-.2,.1,2.3,1.3,.03,.006,.06)
frame(G,0,-.2,.14,2.44,1.44,.02,.08)
frame(C,0,-.2,.15,2.2,1.2,.012,.06)
r10=.55
for i in range(3):
 x=(i-1)*.66
 for s in [-1,1]:box(B,x+s*.3,-.2,.12,.05,.6,.62,.01)
 group('dial%d'%i,'rear',(x,-.2,.7))
 prism('ivory' if i!=1 else 'paper',10,r10,.52,.02)
 for k in range(10):
  a=T*k/10;d=r10*cos(pi/10)+.006
  on={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcdfg'}[k]
  bars={'a':((-1,1),(1,1)),'b':((1,1),(1,0)),'c':((1,0),(1,-1)),'d':((-1,-1),(1,-1)),'e':((-1,0),(-1,-1)),'f':((-1,1),(-1,0)),'g':((-1,0),(1,0))}
  for q in on:
   (u0,v0),(u1,v1)=bars[q];g=.16
   P0=onface(k,10,r10,.07*(u0+(u1-u0)*g),.12*(v0+(v1-v0)*g),.008)
   P1=onface(k,10,r10,.07*(u1-(u1-u0)*g),.12*(v1-(v1-v0)*g),.008)
   line('soot',[P0,P1],.016,5)
 at('rear')
# a copper hood masks the wheels so only one numeral of each shows
Z=1.33
for y,h in [(.25,.54),(-.67,.58)]:box(C,0,y,Z,2.44,h,.05,.01,.04)
for x in [-1.1,1.1]:box(C,x,-.2,Z,.24,1.44,.05,.01,.04)
for x in [-1.2,1.2]:box(D,x,-.2,.7,.04,1.44,1.26,.008)
for y in [.5,-.92]:box(D,0,y,.7,2.44,.04,1.26,.008)
frame(G,0,-.2,Z+.03,2.44,1.44,.02,.05)
for i in range(2):box(G,(i-.5)*.66,-.2,Z+.03,.03,.36,.02,.004)
frame(G,0,-.2,Z+.03,2.0,.38,.012,.03)
for i in range(3):
 x=(i-1)*.66
 arrow(x,.22,Z+.04,.07,0,G);arrow(x,-.62,Z+.04,.07,2,G)
# autumn trees in relief on either side, leaves turning from green to red
random.seed(9)
for sgn in [-1,1]:
 bx=sgn*2.9
 trunk=[(bx,-1.75,.1),(bx+.05*sgn,-.9,.1),(bx-.05*sgn,-.2,.1),(bx,.4,.1)]
 line('oak',trunk,.11,8)
 for k in range(9):
  a=(k-4)*.32
  p0=(bx+sin(a)*.1,.2+abs(a)*.2,.1)
  p1=(bx+sin(a)*1.3,.2+cos(a)*1.1,.1)
  line('oak',[p0,((p0[0]+p1[0])/2,(p0[1]+p1[1])/2+.15,.1),p1],.035-.002*abs(k-4),6)
 for k in range(70):
  a=random.uniform(-1.5,1.5);d=random.uniform(.4,1.5)
  x,y=bx+sin(a)*d,.25+cos(a)*d*.95
  if y>1.65:continue
  maple(random.choice(['maple','rust','birch','ochre','oak']),x,y,.13+.01*random.random(),random.uniform(.08,.14),random.uniform(0,T),.01)
 for k in range(8):
  maple(random.choice(['maple','birch','rust']),bx+random.uniform(-1.2,1.2),-1.6+random.uniform(-.1,.1),.1,.09,random.uniform(0,T),.008)
 line(G,[(bx-1.5,-1.7,.1),(bx+1.5,-1.7,.1)],.012,4)
# a small eye above the window: the wheels answer what is seen
for s in [-1,1]:
 line(G,[(-.26+.52*t,.95+s*.1*sin(pi*t),.13) for t in np.linspace(0,1,12)],.012,5)
cyl('amber',0,.95,.12,.06,.03,.008,20);cyl('soot',0,.95,.145,.03,.01,.004,12)
