# A folding alidade, stored horizontally in the lid fascia.
# Clockwise-looking brass reticle carried on a fixed transverse bearing.
at('lid')
face('alidade','lid',0,2.61,.277)
for x in [-1.297,1.43]:
 cyl(D,x,0,-.278,.118,.228,.012,36)
 cyl(B,x,0,-.092,.122,.033,.005,36)
 wire(G,x,0,-.059,.111,.009,32)
group('sight','alidade',(-1.297,0,0))
plate(B,1.269,0,-.048,2.671,.156,.084,.068,.009)
plate(N,1.268,0,.032,2.609,.117,.029,.056,.009)
for i in range(44):
 x=.231+i*.047
 box(G,x,-.024,.058,.011,.031 if i%4 else .064,.012,.003)
for x in [.134,2.337]:
 for j in range(3):plate(G,x+.039*j,0,-.05,.022,.186,.129,.011,.004)
cyl(D,0,0,-.072,.163,.121,.015,36)
wire(G,0,0,.046,.14,.017,32)
screw(0,0,.058,.096)
# Three receiving cups. Their stones shine in sympathy with the stars on the flank.
for i in range(3):
 at('sight')
 x=.846+.46*i
 cyl(B,x,0,.032,.094,.052,.007,32)
 wire(G,x,0,.083,.084,.011,32)
 group('cup'+str(i),'sight',(x,0,.087))
 pearl('glass',0,0,.001,.071,.034,16)
group('scope','sight',(2.727,0,0))
ring(D,0,0,-.047,.263,.067,.089,.009,72)
ring(G,0,0,.034,.248,.054,.026,.006,72)
for z in [-.037,.022,.051]:
 wire(G,0,0,z,.266-.021*(z>.04),.009,64)
wire(INK,0,0,.061,.206,.006,48)
for i in range(4):
 a,b=polar(.201,i,4)
 line(G,[(a,b,.034),(a*.274,b*.274,.034)],.005,6)
 x,y=polar(.232,i,4)
 stud(x,y,.058,.021)
wire(G,0,0,.034,.055,.005,32)
group('finder','scope')
wire('glass',0,0,.061,.221,.008,56)
# Set three extra garnet stars. Their positions are measured again in the WebGL scene.
for i,(x,b) in enumerate([(-1.421,.507),(-.812,.549),(.643,.428)]):
 group('pole'+str(i),'singer',flank(x,b,-1,.039),(P-b,0,-.24*i))
 cyl(D,0,0,-.055,.074,.059,.006,32)
 wire(G,0,0,.012,.064,.012,32,8)
 pearl('glass',0,0,.015,.054,.041,18)
 for j in range(4):
  u,v=polar(.09,j,4)
  box(G,u,v,-.006,.016,.049,.018,.003,.007,-j*P)

