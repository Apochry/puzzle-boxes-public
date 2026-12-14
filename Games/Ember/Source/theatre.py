# The open corner: a shadow theatre with two plaster screens, sixteen sockets and twelve blocks
at('case')
fx,fy=(X0+AX)/2,(Y0+AY)/2
box(D,fx,fy,.93,AX-X0,AY-Y0,.07,.01)
box('paper',fx,fy,.99,AX-X0-.1,AY-Y0-.1,.012,.003)
# plaster screens framed in copper
box(D,AX+.04,fy,.95,.08,AY-Y0+.04,CEIL-.95,.01)
box(D,fx,AY+.04,.95,AX-X0+.04,.08,CEIL-.95,.01)
box('paper',AX-.005,fy-.02,AZ+.02,.02,AY-Y0-.2,CEIL-AZ-.15,.004)
box('paper',fx-.02,AY-.005,AZ+.02,AX-X0-.2,.02,CEIL-AZ-.15,.004)
for z in [AZ+.03,CEIL-.1]:
 line(C,[(AX-.02,Y0+.05,z),(AX-.02,AY-.02,z),(X0+.05,AY-.02,z)],.025,6)
line(C,[(AX-.02,AY-.02,AZ+.03),(AX-.02,AY-.02,CEIL-.1)],.03,6)
# Target skylines in gold leaf, one step per socket
def skyline(prof,wall):
 pts=[]
 for k,h in enumerate(prof):
  z=AZ+CUBE*h
  a=-.28-PITCH*k
  for t in [a+PITCH/2,a-PITCH/2]:pts.append((t,z))
 pts=[(pts[0][0],AZ+.04)]+pts+[(pts[-1][0],AZ+.04)]
 for t,z in pts:pass
 if wall=='x':line(G,[(AX-.034,AY+t,z) for t,z in pts],.014,5)
 else:line(G,[(AX+t,AY-.034,z) for t,z in pts],.014,5)
skyline(art['cols'],'y');skyline(art['rows'],'x')
# little lantern emblems beside each screen show which hook lights it
for k,(x,y) in enumerate([(X0+.25,AY-.03),(AX-.03,Y0+.25)]):
 cyl('amber',x,y,CEIL-.45,.06,.08,.01,16)
# Sockets
for i in range(16):
 x,y=cellxy(i)
 group('cell%d'%i,'case',(x,y,AZ))
 box(B,0,0,0,PITCH-.04,PITCH-.04,.012,.003)
 frame(G,0,0,.012,PITCH-.06,PITCH-.06,.008,.02)
 at('case')
# Blocks: walnut cubes inlaid with a gilt leaf on top and sides
for k in range(art['blocks']):
 group('blk%d'%k,'case',(0,0,0))
 m='ochre'
 box(m,0,0,0,CUBE-.01,CUBE-.01,CUBE-.005,.02,.0)
 maple(G,0,0,CUBE-.01,.11,.7,.008)
 for a in range(4):
  c,s=cos(a*H),sin(a*H)
  for u in [-.06,.06]:
   x,y=c*(CUBE/2)-s*u,s*(CUBE/2)+c*u
   line(G,[(x,y,.06),(x,y,CUBE-.06)],.006,4)
 at('case')
# The spare-block tray stands on the table in front of the corner
box(W,-3.62,-4.1,.0,2.92,1.1,.09,.02,.06)
box('velvet',-3.62,-4.1,.07,2.8,.98,.03,.006,.05)
frame(G,-3.62,-4.1,.09,2.84,1.02,.016,.05)
# Hooks: the lamp post on the lid, a bracket on the front of the overhang, a bracket at the west
def bracket(x,y,z,dx,dy):
 # scrolled iron arm from the wall to the hook point
 L=math.hypot(dx,dy);ux,uy=dx/L,dy/L
 sx,sy=x-ux*L,y-uy*L
 box(D,sx-ux*.04,sy-uy*.04,z-.25,.16 if abs(uy)>.5 else .1,.1 if abs(uy)>.5 else .16,.5,.01)
 pts=[(sx+ux*L*t,sy+uy*L*t,z+.08*sin(pi*t)) for t in np.linspace(0,1,10)]
 line(K,pts,.03,8)
 sc=[(sx+ux*L*(.2+.35*t)+0,sy+uy*L*(.2+.35*t),z-.05-.22*sin(pi*t)) for t in np.linspace(0,1,10)]
 line(K,sc,.018,6)
 line(G,[(x,y,z+.04),(x,y,z-.07)],.02,6)
 wire(G,x,y,z-.09,.04,.012,16)
group('hook1','case',(-3.65,-3.85,3.98))
group('hook2','case',(-5.65,-1.85,3.98))
at('case')
bracket(-3.65,-3.85,4.15,0,-.75)
bracket(-5.65,-1.85,4.15,-.75,0)
