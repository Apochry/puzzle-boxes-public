# Square clockwork house. Each instrument runs in a pair of radial shoes.
group('chassis','foot',(0,0,.906))
box(K,0,0,0,3.247,3.247,.064,.019,.09)
box(B,0,0,.044,3.202,3.202,.029,.009,.083)
for j in range(4):
 a=j*P
 # Rail is flush with the two runners. Leave the central mechanism free.
 box(K,*radial(0,-1.556,a),.063,2.604,.092,.062,0,0,a)
 for s in [1,-1]:
  x,y=radial(1.145*s,-1.712,a)
  box(B,x,y,.054,.183,.593,.046,.012,.061,a)
  box(K,x,y,.097,.109,.504,.0278,.006,.025,a)
  cyl(G,*radial(1.145*s,-1.955,a),.118,.024,.006,.001,24)
# A single open framework with a roof. Pulled vertically clear after all frames are off.
group('canopy','foot',(0,0,0))
for j in range(4):
 a=j*P
 # Full-height corner stock behind each fluted post meets both sliding backs.
 cheek=[(1.302,1.302),(1.302,1.601),(1.438,1.601),(1.601,1.438),(1.601,1.302)]
 shape(W,[radial(u,-v,a) for u,v in cheek],.968,2.818)
 for u,v in [(1.326,1.602),(1.602,1.326)]:
  cyl(B,*radial(u,-v,a),1.048,.009,2.678,.002,12)
 x,y=radial(1.492,-1.492,a)
 cyl(D,x,y,.968,.134,2.831,.012,32)
 for i in range(8):
  xx,yy=polar(.132,i,8);cyl(G,x+xx,y+yy,1.133,.016,2.545,.004,10)
 for h in [1.029,3.719]:
  cyl(B,x,y,h-.052,.169,.104,.011,36)
  wire(G,x,y,h,.171,.013,32)
for m,z,w,h in [(K,3.786,3.362,.049),(G,3.831,3.444,.043),(W,3.87,3.387,.049),(B,3.912,3.341,.026),(N,3.934,3.276,.014)]:
 if z<=3.786:
  box(m,0,0,z,w,w,h,.011,.173)
 else:
  # Continuous mitred moulding, with no butt joints across the roof.
  def course(x,y,c,t):
   return [(u,v,t) for u,v in [(-x+c,-y),(x-c,-y),(x,-y+c),(x,y-c),(x-c,y),(-x+c,y),(-x,y-c),(-x,-y+c)]]
  r=w/2
  join(m,[course(r,r,.076,z),course(r,r,.076,z+h-.005),course(r-.005,r-.005,.073,z+h),course(1.086,.791,.027,z+h),course(1.081,.786,.024,z+h-.005),course(1.081,.786,.024,z)],True)
swage(G,0,0,3.945,3.18,3.18,.162,.014)
swage(B,0,0,3.947,3.10,3.10,.15,.007)
for s in [-1,1]:
 for t in [-1,1]:
  x=1.368*s;y=1.368*t
  gem(x,y,3.945,.113,J,.261,n=24)
  curl(G,[(1.365*s,t*1.12),(1.47*s,.723*t),(1.309*s,.508*t),(1.009*s,.42*t)],3.961,.012)
  curl(G,[(1.278*s,1.182*t),(.931*s,1.465*t),(.366*s,1.32*t),(.085*s,.832*t)],3.961,.009)
  foliage('olive',curve((1.243*s,1.081*t),(.84*s,1.057*t),(.77*s,1.323*t),(.513*s,1.112*t)),3.955,.051,.022)
  foliage(F,curve((1.221*s,1.15*t),(.908*s,1.456*t),(.609*s,1.37*t),(.289*s,1.179*t)),3.952,.061,.018)
  gem(1.267*s,.833*t,3.948,.054,I,.422,n=20)
 bloom(0,1.273*s,3.947,.206,6,I,G,0)
 for k in range(5):screw(1.448*s,(k-2)*.218,3.945,.036)
box(Q,0,0,3.827,2.164,1.574,.015,.003,.024)
swage(G,0,0,3.952,2.2,1.64,.162,.009)
# the removable pierced brass grille (4 x 3 apertures)
group('grille','canopy',(0,0,3.96))
def cel(i):return ((i%4-1.5)*.463,(1-i//4)*.407)
win=[2,4,11]
for i in range(12):
 x,y=cel(i)
 if i not in win:
  box(B,x,y,0,.467,.412,.018,.004,.008)
  box(E,x,y,.016,.421,.369,.011,.004,.041)
  for s in [1,-1]:
   for t in [1,-1]:
    foliage(G,curve((x,y),(x+s*.057,y+t*.094),(x+s*.106,y+t*.13),(x+s*.169,y+t*.158),9),.027,.038,.013,None)
  cyl(I,x,y,.028,.043,.013,.003,16)
 else:
  swage(G,x,y,.017,.428,.379,.062,.018)
  for k in range(win.index(i)+1):pearl(I,x+(k-win.index(i)/2)*.068,y-.19,.028,.022,.014,10)
for k in range(5):box(G,(k-2)*.463,0,0,.038,1.260,.034,.007,.011)
for k in range(4):box(G,0,(k-1.5)*.407,0,1.88,.038,.034,.007,.011)
for s in [-1,1]:
 box(B,s*.979,0,0,.117,.669,.031,.007,.041)
 for i in range(7):box(G,s*.981,.074*(i-3),.029,.091,.024,.012,.004,.006)
star(G,-.953,.586,.022,.081,.014,4)
def wall(i):
 # 2.62 wide, base at 1.031, upper lip at 3.771
 a=i*P;name='panel'+str(i)
 face(name,'foot',a,1.573,1.031)
 box(K,0,1.3775,0,2.604,2.755,.12,.012)
 box(W,0,1.369,.103,2.587,2.719,.083,.018,.082)
 box([N,'garnet',N,'azure'][i],0,1.373,.182,2.461,2.603,.027,.009,.105)
 swage(G,0,1.362,.219,2.53,2.663,.093,.021)
 swage(B,0,1.373,.218,2.419,2.539,.133,.009)
 for s in [1,-1]:
  for t in [1,-1]:
   length=[.508,.64,.804,.653][i]
   xx=1.148*s;yy=1.363+1.16*t
   lathe(B,xx,yy,[(.094,.193),(.097,.212),(.088,.243),(.081,.261),(.063,.285),(.062,length-.136),(.078,length-.119),(.084,length-.085),(.101,length-.073),(.101,length-.033),(.087,length-.023)],32)
   cyl(N,xx,yy,.281,.067,length-.411,.011,28)
   for h in [.223,.269,length-.146,length-.118,length-.083,length-.04]:wire(G,xx,yy,h,.086 if h<.261 or h>length-.116 else .067,.009,24)
   for u in range(6):
    dx,dy=polar(.066,u,6)
    cyl(G,xx+dx,yy+dy,.285,.006,length-.423,.002,7)
   # The leather tread is proud of its countersunk jewel when the frame is laid flat.
   cyl(D,xx,yy,length-.028,.089,.02,.004,44)
   ring('leather',xx,yy,length-.013,.087,.037,.023,.005,44)
   wire(G,xx,yy,length-.011,.087,.005,44)
   gem(xx,yy,length-.012,.043,flowers[i][1],.196,n=24)
  for k in range(8):
   y=.5+k*.271
   box(B,1.155*s,y,.21,.059,.059,.016,.005,.013,pi/4)
  curl(G,[(s*.229,.256),(s*.499,.425),(s*.783,.204),(s*1.023,.442)],.23,.014)
  foliage(F,curve((s*.399,.286),(s*.53,.198),(s*.695,.162),(s*.881,.248)),.216,.054,.035)
  for k in range(6):pearl(I,s*(.39+.097*k),.147,.223,.018,.015,10)
  box(D,s*1.138,.018,.111,.191,.036,.301,.012,.023)
  # guide bolts
  group('tenon%d_%d'%(i,s),name,(s*1.226,2.306,.074))
  box(B,0,0,0,.324,.112,.074,.016,.032)
  at(name)
 cyl(K,0,.338,.21,.246,.086,.017)
 ring(G,0,.338,.263,.239,.05,.061,.013,52)
 group('socket'+str(i),name,(0,.338,.307))
 cyl(B,0,0,-.009,.184,.034,.006,52)
 wire(G,0,0,.023,.163,.008,40)
 glyph(i,0,0,.026,.141,L)
 group('hold'+str(i),name,(0,2.562,.213))
 box(D,0,0,-.008,.677,.18,.056,.012,.074)
 for s in [-1,1]:cyl(D,.257*s,0,-.089,.052,.123,.007,32)
 for s in [1,-1]:
  box(B,s*.257,0,.031,.093,.118,.046,.011,.028)
  cyl(G,s*.257,0,.06,.04,.124,.007,20)
  pearl(G,s*.257,0,.178,.053,.055,14)
 line(G,[(-.264,0,.169),(.264,0,.169)],.037,12)
 for k in range(9):line(B,[(-.161+.037*k,0,.169),(-.149+.037*k,0,.169)],.046,10)
 at(name)
for i in range(4):wall(i)
# Burnished undersides carry small intaglio illustrations. No lettering.
for j in range(4):
 name='inlay'+str(j)
 group(name,'door'+str(j))
 def rule(x0,x1,y,t,m=B):
  line(m,[(x0+(x1-x0)*k/34,y,.013) for k in range(35)],t,6)
 for s in [1,-1]:
  for t,m in [(0,B),(.065,G)]:
   line(m,[((1.812-t)*s,y,.009) for y in [.194+t,2.756-t]],.013-t*.059,7)
   rule(-1.809+t,1.809-t,1.475+(1.281-t)*s,.013-t*.059,m)
  for u in [1,-1]:
   screw(1.616*s,1.475+u*1.089,.012,.036)
   curl(G,[(1.524*s,1.475+u*.968),(.92*s,1.475+u*1.177),(1.017*s,1.475+u*.61),(.618*s,1.475+u*.761)],.016,.012)
   foliage(B,curve((1.54*s,1.475+u*.895),(.91*s,1.475+u*.815),(1.438*s,1.475+u*.436),(1.391*s,1.475+u*.228)),.014,.061,.021)
   foliage(F,curve((1.037*s,1.475+u*.918),(.642*s,1.475+u*.844),(.616*s,1.475+u*1.263),(.125*s,1.475+u*.892)),.012,.071,.026)
  gem(s*1.562,1.475,.013,.085,flowers[j][1],.35,n=16)
 for r in [.883,.932]:
  line(B,[(*[x,y+1.475],.01) for k in range(101) for x,y in [polar(r,k,100)]],.01,6)
 if j==0:
  for s in [-1,1]:
   curl(G,[(0,.889),(.102*s,1.467),(.451*s,1.155),(.465*s,1.623)],.015,.023)
   bloom(.453*s,1.688,.022,.172,4,I,G,0)
  curl(G,[(0,.835),(-.136,1.277),(.179,1.565),(0,1.882)],.013,.027)
  bloom(0,1.912,.018,.232,5,I,G,0)
  gem(0,.841,.023,.081,J,.45,n=16)
 if j==1:
  rule(-.679,.679,1.714,.026,G)
  line(B,[(0,1.044,.012),(0,1.992,.012)],.029,6)
  rule(-.245,.245,1.03,.027,G)
  for s in [-1,1]:
   for t in [-1,1]:
    line(G,[(s*.495,1.71,.015),(s*.495+t*.224,1.184,.015)],.013,6)
   curl(G,[(s*.495-.234,1.18),(s*.495-.15,.991),(s*.495+.15,.991),(s*.495+.234,1.18)],.022,.026)
   gem(s*.495,1.317,.016,.089,I,.4,n=16)
  gem(0,1.714,.012,.091,J,n=14)
 if j==2:
  for x in range(4):
   for y in range(3):
    xx=(x-1.5)*.317;yy=1.487+(y-1)*.317
    frame(G,xx,yy,.016,.301,.302,.012,.021)
    if y*4+x not in [3,4,10]:
     box(B,xx,yy,.013,.139,.139,.014,.003,.017,pi/4)
  star(I,-.641,2.053,.019,.065,.009)
  for k in range(3):wire(G,(k-1)*.231,.843,.019,.073,.012,18)
 if j==3:
  for i in range(5):
   x=(i-2)*.246
   line(G,[(x,1.863,.018),(x,1.031+.101*i,.016)],.032,10)
   gem(x,1.031+.101*i,.022,.071,I,n=18)
  rule(-.535,.535,1.943,.023,G)
  for s in [1,-1]:
   curl(G,[(.096*s,.894),(.217*s,.886),(.278*s,.975),(.34*s,.995)],.013,.014)
 for (p,m),(v,f) in buf.items():
  if p==name:
   for idx,(x,y,z) in enumerate(v):
    d=2.886-z;v[idx]=(d*sin(x/3.026),2.95-y,d*cos(x/3.026)-2.96)

