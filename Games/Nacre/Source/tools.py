# A working chart drawer. The stepped bead at the front is wider than the aperture.
group('drawer','case',(0,-2.302,.708))
plate(W,0,.912,0,6.391,1.818,.102,.058,.015)
for s in [-1,1]:
 plate(W,s*3.138,.91,.044,.117,1.808,.506,.037,.009)
 plate(B,s*3.138,.91,.543,.114,1.784,.018,.039,.005)
plate(B,0,1.773,.078,6.254,.09,.453,.03,.009)
plate(W,0,1.758,.095,6.186,.081,.455,.023,.009)
plate('silk',0,.884,.102,6.189,1.739,.061,.126,.019)
rim(AU,0,.884,.158,6.078,1.634,.012,.18,.016,.002)
rim('velvet',0,.884,.156,5.968,1.541,.044,.18,.043,.009)
# Pinstripes stitched into the velvet around each tool
for x in [-2.631,-.08,2.623]:
 for s in [-1,1]:
  for k in range(1 if s==-1 else 0,4):
   u=.884+.129*s*k
   shape(AU,[(x-.054,u),(x,u-.049),(x+.054,u),(x,u+.049)],.164,.004)
for i in range(8):
 x,y=polar(.65,i,8)
 stud(x-1.117,y+.879,.166,.027)
wire(B,-1.117,.879,.164,.609,.009,60)
contour(B,1.278,.881,.167,2.174,.697,.246,.009)
# Twin stacks of visible dovetails and gold stitching in the chart drawer.
for s in [-1,1]:
 for j in range(5):
  x=s*3.138
  y=.296+j*.296
  screw(x,y,.544,.028)
  for k in [-1,1]:
   q=.156 if k<0 else 1.648
   box(B,s*3.196,q,.124+j*.081,.013,.111,.047,.003,.003)
 for j in range(51):
  x=-2.753+j*.11
  dash('bone',x-.027,.884+.714*s,x+.026,.884+.714*s,.181,.004,5)
 for j in range(6):
  x=.377+j*.364
  shape(B,[(x-.114,.877+.511*s),(x,.877+.453*s),(x+.114,.877+.511*s),(x,.877+.57*s)],.164,.006)
  pearl('red',x,.877+.511*s,.173,.018,.011,10)
# Larger escutcheon overlaps the aperture. Retaining tracks at the back.
face('pull','drawer',0,.012,.288)
plate(D,0,.009,0,6.982,.58,.059,.044,.013)
plate(W,0,0,.056,6.903,.574,.06,.049,.015)
plate(N,0,0,.099,6.849,.531,.043,.049,.008)
rim(G,0,0,.123,6.868,.56,.039,.071,.037)
rim(B,0,0,.142,6.69,.456,.023,.117,.014,.004)
for s in [-1,1]:
 x=.644*s
 cyl(B,x,0,.131,.156,.083,.012,36)
 wire(G,x,0,.187,.153,.008,30)
 cyl(D,x,0,.201,.094,.162,.018,32)
 wire(B,x,0,.267,.089,.012,32)
 for j in [-1,1]:
  x0=s*(.836 if j==1 else 3.182)
  pts=[(x0+s*j*u,v) for u,v in [(0,.001),(.397,.29),(.893,-.212),(1.581,.06)]]
  accent(AU,pts,.147,.014,.013)
  for i in range(5):
   u,v=curve(*pts,20)[3+i*3]
   a=.35 if i%2 else -.35
   path=curve((u,v),(u+s*j*.037,v+a*.19),(u+s*j*.196,v+a*.29),(u+s*j*.257,v+a*.261),11)
   foliage(G if i%3 else Z,path,.146,.023,.014,None)
 for k in range(5):
  u,v=polar(.074,k,5)
  ellipse(NA,s*2.039+u,v,.167,.037,.061,.014,-k*T/5,12,6)
 pearl(Y,s*2.039,0,.181,.043,.021,12)
 screw(3.303*s,0,.161,.065)
# Forged bail and engraved ebony grip
grip=curve((-.646,0,.32),(-.646,-.059,.485),(-.599,-.095,.489),(-.411,-.095,.489),24)
line(B,grip+[(-x,y,z) for x,y,z in grip[::-1]],.052,18)
for j in range(12):
 a=j*pi/6
 line(AU,[(x,-.095+.067*sin(q),.49+.067*cos(q)) for i in range(16) for x in [-.339+.678*i/15] for q in [a+i*.078]],.0033,5)
line(N,[(-.398,-.095,.49),(.398,-.095,.49)],.068,24)
for x in [-.39,-.339,.339,.39]:
 line(G,[(x,-.095+.07*cos(u*.157079633),.49+.07*sin(u*.157079633)) for u in range(41)],.016,8)
for s in [-1,1]:
 for i in range(12):
  x,y=polar(.124,i,12)
  stud(x+.644*s,y,.218,.018)
 wire(G,.644*s,0,.225,.094,.009,28)
 for k in [11,14,17,20,22]:
  pos=Vector(grip[k]);normal=(Vector(grip[k+1])-Vector(grip[k-1])).normalized()
  side=normal.cross(Vector((0,1,0))).normalized();up=normal.cross(side)
  circ=[pos+.052*(cos(a)*up+sin(a)*side) for u in range(33) for a in [u*T/32]]
  line(G,[(-s*x,y,z) for x,y,z in circ],.005,7)
group('drop','pull',(0,.095,.197))
at('pull')
plate(D,0,.014,.131,.215,.285,.067,.091)
plate(INK,0,.016,.194,.117,.224,.014,.056)
at('drop')
plate(B,0,0,0,.301,.291,.031,.136,.009)
cyl(VS,0,0,.026,.114,.027,.008,36)
star(G,0,0,.053,.091,.014,6)
at('drawer')
cyl('velvet',1.856,.877,.163,.139,.111,.026,32)
# The lens has a focusing knob, bezel scale, wrapped handle and a lanyard eye.
group('loupe','drawer',(-1.117,.879,.17),(0,0,.112))
ring(D,0,0,.002,.58,.145,.115,.012,86)
# Embossed caseback, visible when the player turns over the glass.
group('hallmark','loupe',(0,0,.003),(pi,0,0))
ring(N,0,0,-.004,.553,.112,.008,.002,88)
for v in [.55,.539,.454,.44]:wire(AU,0,0,.004,v,.004,84)
for i in range(24):
 a=i*T/24
 pat=[radial(*q,a) for q in [(.463,0),(.486,-.056),(.516,-.017),(.53,0)]]
 accent(G if i%3 else Z,pat,.005,.009,.005,10)
 dx,dy=polar(.491,i+.27,24)
 pearl(NA,dx,dy,.005,.008,.005,9)
at('loupe')
ring(B,0,0,.09,.561,.12,.106,.012,88)
for z in [.061,.092]:wire(G,0,0,z,.572,.014,84,8)
ring(N,0,0,.182,.554,.107,.021,.008,96)
ticks(G,0,0,.201,.544,96,.008,.056,.008,4)
wire(G,0,0,.206,.457,.012,88,8)
coloradd('crystal','23bfc4',.085,.116)
pearl('crystal',0,0,.113,.456,.129,84)
group('knob','loupe',(.565,0,.103),(0,P,0))
lathe(D,0,0,[(.049,-.031),(.05,.032),(.093,.046),(.09,.116),(.072,.129)],36)
for i in range(24):
 x,y=polar(.091,i,24)
 line(B,[(x,y,.047),(x,y,.116)],.006,7)
cyl(N,0,0,.125,.072,.006,.002,28)
for i in range(3):
 a=i*T/3
 path=[(x,y,.132) for j in range(22) for x,y in [radial(.022+.027*cos(j*.214),.027*sin(j*.214),a)]]
 line(G,path,.003,6)
 pearl(Z,*path[-1],.009,.005,9)
at('loupe')
for s in [-1,1]:
 for t in [-1,1]:
  screw(.356*s,.356*t,.206,.031)
group('handle','loupe',(-.523,0,.091),(0,-P,0))
lathe(B,0,0,[(.118,0),(.116,.094),(.096,.128),(.076,.145),(.081,.194),(.106,.227),(.117,.301),(.096,.676),(.061,.704),(.069,.769)],32)
cyl(W,0,0,.289,.117,.363,.012,48)
for j in range(6):
 a=T*j/6
 line(B,[(.116*sin(a+u),.116*cos(a+u),.289+.361*u) for k in range(13) for u in [k/12]],.006,6)
for z in [.281,.322,.644,.684]:wire(G,0,0,z,.117,.011,32)
at('loupe')
wire(B,-1.379,0,.091,.104,.027,32,8)
group('winder','drawer',(.64,.877,.291),(0,0,-P))
# Offset crank with square drive, a fold of engraved brass and a turned rosewood knob
cyl(D,0,0,-.087,.107,.112,.012,32)
box(B,0,0,-.125,.127,.127,.066,.011,.014)
plate(B,0,.61,-.018,.269,1.516,.067,.129,.013)
group('keyback','winder',(0,1.216,-.018),(pi,0,0))
wire(D,0,0,.001,.111,.008,32)
screw(0,0,.003,.056)
contour(D,0,.605,.001,.177,.889,.069,.005)
for j in range(6):
 y=.277+j*.129
 shape(VS,[(0,y-.043),(.036,y),(0,y+.043),(-.036,y)],0,.004)
 pearl(AU,0,y,.004,.012,.007,9)
at('winder')
plate(N,0,.616,.046,.191,1.38,.022,.094,.006)
for y in [0,1.216]:
 cyl(G,0,y,.035,.166,.059,.013,40)
 cyl(D,0,y,.09,.123,.027,.009,36)
 if y==0:screw(0,y,.118,.068)
for s in [-1,1]:
 for j in range(3):
  y=.178+.288*j
  accent(G,[(0,y),(s*.093,y+.115),(s*.046,y+.187),(0,y+.278)],.067,.012,.011)
lathe(W,0,1.216,[(.052,.101),(.104,.129),(.082,.169),(.101,.211),(.11,.231),(.096,.25),(.052,.258)],32)
for z,r in [(.134,.104),(.226,.111),(.25,.097)]:wire(B,0,1.216,z,r,.01,32)
stud(0,1.216,.259,.034)
for j in range(3):
 y=.178+.288*j
 pearl(Z,0,y+.139,.073,.034,.014,14)
for k in range(12):
 x,y=polar(.095,k)
 stud(x,y,.114,.013,G)
for j in range(12):
 a=j*T/12
 line(B,[(r*sin(a),1.216+r*cos(a),h) for r,h in [(.103,.133),(.082,.169),(.101,.211),(.11,.229)]],.004,6)

