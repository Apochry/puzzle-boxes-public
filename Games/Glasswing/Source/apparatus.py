# Vitreous nerve conduits in independently turning porcelain rotors
at('panel0')
swage(B,0,1.526,.216,1.991,1.933,.095,.016)
tree=[[1,0],[1,2],[1,5],[2,3],[3,7],[4,8],[4,5],[7,11],[8,12],[9,13],[9,10],[10,6],[11,15],[13,12],[13,14]]
for i in range(16):
 x=(i%4-1.5)*.466;y=2.221-(i//4)*.463
 at('panel0')
 cyl(D,x,y,.197,.227,.049,.009,36)
 wire(G,x,y,.254,.222,.009,36)
 group('sap'+str(i),'panel0',(x,y,.242))
 cyl(E,0,0,0,.211,.037,.008,40)
 ends=[a+b-i for a,b in tree if i in (a,b)]+([17] if i==13 else [])
 for adj in ends:
  a={1:1,-1:3,-4:0,4:2}[adj-i]*P
  for s in [-1,1]:
   box(G,*radial(.041*s,.125,-a),.034,.014,.207,.022,.005,.006,-a)
  box('opal',*radial(0,.127,-a),.034,.068,.205,.019,.008,.003,-a)
 if len(ends)==1:
  a={1:1,-1:3,-4:0,4:2}[ends[0]-i]*P
  for k in range(5):
   dx,dy=polar(.112,k+.5,5)
   ellipse(I,*radial(dx,dy,-a),.046,.036,.058,.019,-T*(k+.5)/5-a,14,6)
 gem(0,0,.04,.078,'opal',.663,n=18)
at('panel0')
curl(G,[(0,.54),(-.042,.599),(-.233,.476),(-.233,.601)],.273,.034)
gem(-.233,.538,.283,.072,'opal',.456,n=18)
for s in [-1,1]:
 for j in range(5):
  foliage(F,curve((1.018*s,.457+.365*j),(1.151*s,.537+.365*j),(.983*s,.701+.365*j),(1.111*s,.784+.365*j),16),.207,.039,.039)
# Steelyard. Four weighted enamel beetles on six hooks
at('panel1')
for sign in [1,-1]:
 for i in range(2):
  path=curve((.31*sign,.29),(.94*sign,.58),(.632*sign,.641),(.151*sign,.985+.16*i))
  foliage(B if i==0 else F,path,.207,.07,.046)
  path=curve((1.04*sign,.433),(.72*sign,.75),(.976*sign,.765),(.732*sign,1.141))
  ribbon(G,path,.218,.011,.015)
  pearl(I,*path[-1],.232,.03,n=16)
 scroll(.793*sign,2.16,.225,.211,.16,G,.019,sign)
 foliage(F,curve((1.041*sign,2.284),(.924*sign,2.469),(.761*sign,2.362),(.414*sign,2.262)),.207,.056,.05)
box(B,0,1.113,.207,.097,1.558,.048,.016,.032)
for k in range(-6,7):
 x,y=polar(.652,k,60)
 box(I if k==0 else G,x,1.729+y,.208,.039 if k==0 else .018,.117 if k%3==0 else .063,.026,.004,0,-T*k/60)
line(G,[(*[x,1.729+y],.215) for k in range(-28,29) for x,y in [polar(.555,k,240)]],.011,7)
cyl(D,0,1.729,.206,.149,.182,.022)
group('beam','panel1',(0,1.729,.33))
box(B,0,0,0,2.179,.132,.071,.019,.061)
box(N,0,0,.061,2.088,.071,.021,.009,.035)
shape(G,[(-.069,.012),(-.038,.446),(-.087,.453),(0,.593),(.087,.453),(.038,.446),(.069,.012)],.046,.035,.006)
gem(0,0,.079,.143,J)
for i in range(6):
 x=[-3,-2,-1,1,2,3][i]*.319
 group('peg'+str(i),'beam',(x,0,.087))
 cyl(G,0,0,-.003,.041,.137,.006,24)
 cyl(B,0,0,.123,.061,.029,.004,20)
 pearl(I,0,0,.144,.053,.024,20)
for j in range(4):
 group('bug'+str(j),'beam',([1,-1,2,-3][j]*.319,0,.161))
 wire(G,0,0,0,.078,.016,24,8)
 line(G,[(0,-.068,0),(0,-.229,0)],.016,7)
 for k in range(3):
  wire(B,0,-.097-k*.044,0,.027,.009,16)
 ellipse(G,0,-.35,.002,.137,.198,.061)
 ellipse([J,I,V,'azure'][j],0,-.361,.024,.122,.176,.066)
 ellipse(K,0,-.219,.04,.091,.057,.047)
 for s in [1,-1]:
  pearl(U,s*.047,-.194,.078,.018,.014,10)
  curl(G,[(s*.046,-.219),(s*.099,-.161),(s*.114,-.151),(s*.127,-.2)],.036,.009,10,6)
 for k in range(j+1):
  x,y=((0,0) if j==0 else polar(.069,k+(.5 if j==3 else 0),j+1))
  pearl(Q,x,y-.373,.096,.039,.018,14)
  pearl(I if j!=1 else U,x,y-.373,.11,.028,.017,14)
# The cipher organ, gallery and three captive enamel wheels
def signet(k,x,y,z,r,m=G):
 if k<4:glyph(k,x,y,z,r,m)
 if k==4:wire(m,x,y,z+.008,r*.784,.018,24)
 if k==5:
  for s in [-1,1]:curl(m,[(x-r,y),(x-r*.32,y+s*r*.831),(x+r*.32,y+s*r*.831),(x+r,y)],z+.008,.014,12,6)
  pearl(m,x,y,z+.009,r*.25,r*.146,16)
at('panel2')
box(B,0,1.773,.205,2.123,1.389,.036,.013,.116)
box(N,0,1.773,.239,2.051,1.312,.012,.004,.088)
for i,k in enumerate([1,0,5,2,3,4,0,4,5,1,3,2]):
 x,y=cel(i);y+=1.773
 swage(B,x,y,.253,.411,.361,.048,.009)
 signet(k,x,y,.25,.136,I)
star(I,-.962,2.359,.25,.077,.013,4)
for s in [-1,1]:
 for t in [1,-1]:
  box(G,.991*s,1.773+t*.322,.232,.159,.055,.088,.013,.019)
  box(G,.973*s,1.773+t*.322,.315,.166,.055,.027,.006,.012)
 for k in range(4):pearl(I,s*(.897+k*.039),.669,.214,.014,.016,14)
for j in range(3):
 x=(j-1)*.621
 at('panel2')
 box(K,x,.831,.205,.59,.478,.022,.006,.024)
 for d in [-1,1]:
  # Flared bridge feet, rounded bearing cheeks, inset side covers and axle.
  group('housing%d_%d'%(j,d),'panel2',(x+d*.219,.831,.469),(0,d*P,0))
  def cheek(poly):return [(u*d,v) for u,v in poly]
  shape(B,cheek([(.249,-.201),(.249,.201),(.181,.219),(-.167,.219),(-.253,.187),(-.253,.142),(-.181,.083),(-.181,-.083),(-.253,-.142),(-.253,-.187),(-.167,-.219),(.181,-.219)]),0,.049,.009)
  cyl(D,0,0,.043,.157,.014,.005,48)
  cyl(N,0,0,.056,.13,.007,.003,44)
  wire(G,0,0,.06,.13,.006,44,8)
  cyl(B,0,0,.062,.083,.011,.005,40)
  screw(0,0,.071,.047)
  for v in [-1,1]:
   line(G,[(d*.189,v*.159,.05),(d*.069,v*.16,.05)],.006,8)
  at('panel2')
  screw(x+d*.242,.831,.65,.019)
  box(B,x,.831+d*.171,.679,.463,.085,.077,.012,.016)
  box(N,x,.831+d*.171,.752,.441,.052,.016,.006,.013)
  for i in range(3):pearl(G,x+(i-1)*.045,.831+d*.171,.770,.013,.009,10)
 group('dial'+str(j),'panel2',(x,.831,.469))
 group('spool'+str(j),'dial'+str(j),(0,0,0),(0,P,0))
 cyl(S,0,0,-.227,.041,.454,.006,32)
 cyl(D,0,0,-.212,.185,.424,.011,48)
 for s in [-1,1]:wire(G,0,0,.19*s,.185,.009,44)
 for k in range(6):
  a=k*T/6
  group('sign%d_%d'%(j,k),'dial'+str(j),(0,-.175*sin(a),.175*cos(a)),(a,0,0))
  box(E,0,0,0,.338,.211,.029,.009,.015)
  signet(k,0,0,.028,.089,I)
  for d in [1,-1]:box(G,d*.136,0,.03,.016,.118,.01,.003,.004)
# A mechanical carillon, individual reeds above a pinned cylinder
at('panel3')
for s in [-1,1]:
 box(B,s*.893,1.487,.21,.083,1.884,.048,.019,.04)
 box(G,s*.902,1.999,.246,.105,.75,.054,.016,.049)
 for k in range(5):screw(s*.898,1.715+k*.137,.297,.025)
 box(D,s*.863,.906,.202,.105,.358,.336,.024,.047)
 group('sidecap'+str(s),'panel3',(s*.909,.906,.454),(0,s*P,0))
 cyl(B,0,0,0,.082,.021,.008,40)
 wire(G,0,0,.021,.063,.006,40)
 screw(0,0,.02,.035)
 at('panel3')
 wire(G,s*.863,.906,.541,.069,.012,32)
 screw(.863*s,.906,.533,.044)
box(B,0,2.285,.195,1.724,.108,.131,.015,.038)
# Pin the reed heads through the crossbar.
for k in range(5):
 x=(k-2)*.285
 cyl(D,x,2.234,.205,.066,.122,.011,32)
# A fixed trunnion carries the rotating sleeve. Its local Z is the axle.
group('spindle','panel3',(0,.906,.454),(0,P,0))
cyl(S,0,0,-.836,.052,1.672,.006,28)
for s in [-1,1]:
 cyl(B,0,0,.794*s-.016,.104,.032,.007,32)
 wire(G,0,0,.789*s,.105,.009,36)
group('drum','spindle')
lathe(D,0,0,[(.061,-.776),(.139,-.776),(.15,-.763),(.15,.763),(.139,.776),(.061,.776)],64,True)
for s in [-1,1]:
 wire(G,0,0,.755*s,.15,.012,48,8)
 wire(G,0,0,.728*s,.15,.006,48,7)
for i in range(5):
 cyl(B,0,0,(i-2)*.285-.025,.154,.05,.004,48)
 for u in [-1,1]:wire(G,0,0,(i-2)*.285+.023*u,.154,.004,44,6)
for i,k in enumerate([0,3,1,2,0,4,2,1,3,0,4,2,1]):
 x,y=polar(.163,i,13)
 pearl(I,x,y,(k-2)*.285,.026,.022,18)
for j in range(5):
 x=(j-2)*.285
 group('reed'+str(j),'panel3',(x,2.242,.326))
 ht=1.104-j*.069
 # Narrow brass tails put all five plucking points on the same line.
 line(G,[(0,-ht+.084,.022),(0,-ht+.002,.059),(0,-1.122,.128)],.018,10)
 pearl(B,0,-1.122,.128,.025,.021,16)
 box(B,0,-ht/2,0,.185,ht,.061,.017,.089)
 box([R,'honey',F,'azure',V][j],0,-ht/2,.055,.137,ht-.055,.022,.009,.065)
 box(G,0,-ht/2+.031,.076,.018,ht-.293,.014,.004,.008)
 screw(0,-.094,.078,.034)
 gem(0,.104-ht,.077,.073,I,.53,n=20)
 for k in range(j+1):pearl(I,.013*(2*k-j),-.203,.097,.009,.011,8)
cyl(D,-.622,.494,.202,.104,.094,.011,36)
for j in range(3):cyl(B,.437+j*.143,.49,.201,.06,.052,.009,28)
group('music','panel3',(-.622,.494,.254))
gear(0,0,.013,.172,18)
cyl(D,0,0,.062,.125,.05,.008,40)
cyl(E,0,0,.103,.128,.032)
shape(I,[(-.039,.07),(.068,0),(-.039,-.07)],.134,.018,.004)
for j in range(3):
 group('beat'+str(j),'panel3',(.437+j*.143,.49,.248))
 gem(0,0,0,.057,U,n=18)

