# Table, plinth, walnut carcass with an open corner, faces and the folding lid
group('table')
lathe(W,0,0,[(12.7,-.54),(12.8,-.421),(12.813,-.15),(12.6,-.07)],160)
cyl('leather',0,0,-.081,12.57,.079,.016,160)
for r in [6.96,7.032,9.95,10.192,10.247,11.96,12.39]:
 wire(B,0,0,-.006,r,.017,192)
ticks(B,0,0,-.002,10.179,240,.014,.166,.009,5)
for i in range(36):
 x,y=polar(9.59,i,36);maple('maple' if i%3==0 else 'ochre',x,y,-.008,.2 if i%3==0 else .12,-T*i/36,.01)
group('case')
for x in [X0+.31,X1-.31]:
 for y in [Y0+.31,Y1-.31]:
  lathe(B,x,y,[(.36,.002),(.39,.048),(.33,.099),(.415,.176),(.44,.231),(.401,.298),(.25,.36),(.338,.46),(.378,.521)],56)
  for z,r in [(.086,.35),(.237,.438),(.337,.332),(.411,.36)]:wire(G,x,y,z,r,.023,48)
for m,w,d,z,h,b in [(W,10.37,7.0,.427,.35,.061),(G,10.41,7.04,.493,.078,.019),(D,10.27,6.91,.704,.105,.032),(G,10.15,6.79,.781,.056,.014),(N,9.95,6.6,.832,.122,.011)]:
 box(m,0,0,z,w,d,h,b,.47)
# Walnut carcass: a hollow well under the lid; the corner from (X0,Y0) to (AX,AY) is open to the room
WI=.2
box(W,(X0+X1)/2,(AY+Y1)/2,.93,X1-X0-.1,Y1-AY-.05,.12,.02)
box(W,(AX+X1)/2,(Y0+AY)/2,.93,X1-AX-.05,AY-Y0-.1,.12,.02)
box(W,(AX+X1)/2,Y0+.05+WI/2,.93,X1-AX-.05,WI,4.02,.01)
box(W,0,Y1-.05-WI/2,.93,X1-X0-.1,WI,4.02,.01)
box(W,X1-.05-WI/2,0,.93,WI,Y1-Y0-.1,4.02,.01)
box(W,X0+.05+WI/2,(AY+Y1)/2,.93,WI,Y1-AY-.05,4.02,.01)
box(W,(X0+AX)/2,(Y0+AY)/2,CEIL,AX-X0,AY-Y0,1.0,.02,.1)
# Pilasters at the four true corners and at the two edges of the open corner
for x,y in [(X1,Y0),(X1,Y1),(X0,Y1)]:
 column(x-math.copysign(.05,x),y-math.copysign(.05,y),.93,.26,4.04)
column(AX-.05,Y0-.02,.93,.2,4.04)
column(X0-.02,AY-.05,.93,.2,4.04)
# a pendant finial hangs where a fifth column would stand
group('pendant','case',(X0+.12,Y0+.12,CEIL))
lathe(B,0,0,[(.0,.06),(.2,.04),(.24,-.04),(.16,-.12),(.19,-.25),(.1,-.38),(.13,-.5),(.0,-.66)],40)
for z,r in [(-.04,.24),(-.25,.19),(-.5,.13)]:wire(G,0,0,z,r,.02,40)
pearl('maple',0,0,-.7,.08,.1,16)
at('case')
# Cornice: a frame around the well, and a little deck over the open corner
WX,WY=X1-.05-WI,Y1-.05-WI
for m,o,z,h in [(D,0,4.95,.12),(G,.08,5.04,.05),(W,.14,5.08,.14),(G,.08,5.2,.04)]:
 box(m,0,-(WY+(3.31+o-WY)/2),z,10.22+o*2,3.31+o-WY,h,.02)
 box(m,0,(WY+(3.31+o-WY)/2),z,10.22+o*2,3.31+o-WY,h,.02)
 box(m,-(WX+(5.11+o-WX)/2),0,z,5.11+o-WX,2*WY,h,.02)
 box(m,(WX+(5.11+o-WX)/2),0,z,5.11+o-WX,2*WY,h,.02)
box(W,(-WX+AX)/2,(-WY+AY)/2,4.95,AX+WX,AY+WY,.35,.01)
box('loam',(-WX+AX)/2,(-WY+AY)/2,5.25,AX+WX-.06,AY+WY-.06,.05,.01)
def pumpkin(x,y,z,r):
 lathe('pumpkin',x,y,[(0,z),(r*.7,z+r*.06),(r,z+r*.42),(r*.78,z+r*.82),(0,z+r*.88)],28)
 for k in range(8):
  a=T*k/8;line('rust',[(x+r*1.01*sin(pi*t)*cos(a),y+r*1.01*sin(pi*t)*sin(a),z+r*.88*t) for t in np.linspace(.08,.92,7)],r*.05,4)
for x,y,r in [(-4.2,-2.4,.22),(-3.5,-2.1,.15),(-3.0,-2.5,.12),(-4.3,-1.5,.13)]:
 pumpkin(x,y,5.3,r)
 line('moss',[(x,y,5.3+r*.85),(x+r*.2,y+.05,5.3+r*1.25)],r*.09,5)
for i in range(60):
 t=i/60;x=-5.0+10.0*t
 for y in [-3.39,3.39]:box(C,x,y,5.12,.07,.03,.07,.008,0,pi/4)
# local Z points outward, Y runs up a vertical face
faces=[('north',(1.2,Y0-.02,2.94),0,7.1),('east',(X1+.02,0,2.94),H,5.7),('rear',(0,Y1+.02,2.94),pi,9.3),('west',(X0-.02,1.2,2.94),-H,3.4)]
for name,p,rot,w in faces:
 group(name,'case',p,(H,0,rot))
 bordered(0,0,-.036,w+.106,3.86,N if name!='west' else 'plum')
 for d in [-1,1]:
  for u in [-1,1]:screw(d*(w/2-.13),u*1.76,.062)
 # a running border of oak leaves across the top
 n=int(w/.42)
 for j in range(n):
  x=(j+.5-n/2)*.42
  oakleaf('oak' if j%2 else 'ochre',x,1.72,.06,.11,H+(.4 if j%2 else -.4),.012)
at('case')
# Overhang ceiling above the open corner: coffered with a copper star
cx,cy=(X0+AX)/2,(Y0+AY)/2
box('plum',cx,cy,CEIL-.02,AX-X0-.15,AY-Y0-.15,.03,.005)
frame(G,cx,cy,CEIL-.03,AX-X0-.3,AY-Y0-.3,.018,.1)
star(G,cx,cy,CEIL-.05,.55,.02,8,0,.35)
