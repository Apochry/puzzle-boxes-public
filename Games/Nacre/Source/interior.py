# The internal cheeks sit just behind the sliding tables.
for i in range(4):
 w=3.532 if i%2 else 7.091
 face('lining'+str(i),'case',i*P,-(3.575 if i%2 else 1.796),3.126)
 plate(N,0,0,-.006,w,.736,.014,.064,.003)
 contour(B,0,0,.009,w-.053,.711,.037,.004,6)
 for s in [-1,1]:
  y=s*.323
  dash(G,-w/2+.081,y,w/2-.081,y,.009,.004)
  for k in range(11 if i%2 else 21):
   x=-w/2+.144+k*(w-.288)/(10 if i%2 else 20)
   pearl(G,x,y,.011,.012,.006,8)
 # The lines of currents in a miniature seascape of midnight enamel.
 for k in range(6):
  pts=[]
  for j in range(104):
   x=(w-.15)*(j/103-.5)
   y=-.207+.041*k+(.066+.011*k)*sin(x*2.91-k*.414)+.039*cos(x*4.311+k*.272)
   pts.append((x,y,.009))
  line([O,TQ,E,B,'celadon',AU][k],pts,.006 if k%2 else .004,6)
 for j in range(-1 if i%2 else -2,2 if i%2 else 3):
  x=(w-.812)*j/(2 if i%2 else 4)
  for k in range(3):
   a=(k-1)*.208
   bird(x+a,.186-.053*abs(k-1),.011,.089 if k==1 else .059,Z,-.18+.19*k)
  for k in [-1,1]:sparkle(x+k*.327,.246,.009,.026,AU)

# A line of engraved trim on each leaf. The underside remains finished when seen from a low angle.
for i in range(2):
 s=i*2-1;x=1.73*s
 face('underRim'+str(i),'bed'+str(i),0,1.759,2.811)
 for y in [-.039,.039]:dash(B,x-1.624,y,x+1.624,y,0,.005,6)
 for k in range(18):
  dx=(k-8.5)*.18
  shape(G if k%2 else VS,[(x+dx-.076,0),(x+dx,-.028),(x+dx+.076,0),(x+dx,.028)],-.002,.008)
 group('beneath'+str(i),'bed'+str(i),(x,0,2.697),(pi,0,0))
 plate(N,0,0,-.003,3.289,2.98,.012,.163,.005)
 for v in [0,.066]:contour(AU,0,0,.009,2.78-v,2.842-v,.143,.004)
 for k in range(4):
  u,v=polar(1.051,k+.5,4)
  wire(AU,u,v,.011,.573,.008,52)
  wire(B,u,v,.01,.53,.006,52)
  star('indigo',u,v,.008,.487,.008,8,0,.496)
  crest(u,v,.019,.254,Z)
# Nine through axles on each double scissor, with rollers riding in the two grooves.
for s in [-1,1]:
 for tier in range(3):
  for k in range(-1,2):
   # The centre roller is stationary in X and the two outer rollers move in opposition.
   group('axle%d_%d_%d'%(s,tier,k),'lift',(k*1.648,s*.648,.054+.072*tier),(-P,0,0))
   cyl(BP,0,0,-.086,.029,.172,.004,18)
   for side in [-1,1]:
    cyl(D,0,0,.079 if side==1 else -.102,.04,.023,.006,22)
    pearl(G,0,0,.102*side,.025,.011,14)
 at('platform')
 for v in [-1,1]:
  plate(D,0,.648*s+.122*v,-.065,3.476,.037,.044,.013,.004)
  plate(BP,0,.648*s+.122*v,-.067,3.366,.024,.009,.01,.003)
 # Steam-bent strips and wave crests on the forward edge of the rocking stage
 face('apron'+str(s),'platform',0 if s<0 else pi,.891,-.001)
 for k in range(29):
  x=(k-14)*.104
  dash(AU,x-.022,-.014,x+.022,.014,.002,.005)
at('platform')
for k in range(6):
 r=.207+.066*k
 line(Z if k%3==0 else B if k%2 else TQ,[(r*1.681*cos(q),r*sin(q),.055) for j in range(97) for q in [j*T/96]],.005,6)
for s in [-1,1]:
 for k in range(9):
  x=-1.287+.321*k
  y=s*(.442+.108*cos(k*.813))
  pearl(G,x,y,.054,.016,.009,9)

