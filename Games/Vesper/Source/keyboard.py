# Antiphon. A geared twelve-division player on the back of the train.
group('score','train',(0,1.462,-.287),(0,pi,0))
for r,z,h,m in [(1.598,-.196,.242,D),(1.637,.041,.059,G),(1.618,.096,.066,MA)]:
 cyl(m,0,0,z,r,h,.023,110)
for r,t in [(1.593,.019),(1.537,.009),(1.285,.023)]:wire(G,0,0,.161,r,t,118)
for j in range(12):
 x,y=polar(1.419,j,12)
 group('voice'+str(j),'score',(x,y,.158))
 medallion(0,0,0,.129,AB)
 if j%2==0:
  rum([1,4,0,3,1,2][j//2],0,0,.087,.099,I)
  if not j:
   diamond(FL,0,.145,.076,.048,.084)
 else:gem(0,0,.082,.063,'amber',n=21)
 at('score')
 x,y=polar(1.42,j+.5,12)
 rosette(x,y,.166,.081,6,G,MI,0)
ticks(GT,0,0,.161,1.536,120,.012,.042,.012,5)
for j,keys in enumerate([[6,5,1,10],[11,2,10,7],[0,1,3,6]]):
 r=1.129-.271*j
 group('drum'+str(j),'score',(0,0,.16))
 ring([RD,LA,MA][j],0,0,0,r+.128,.261,.074,.013,84)
 for u in sides:wire(G,0,0,.074,r+.123*u,.008,84)
 for k in range(12):
  x,y=polar(r,k,12)
  u,v=polar(r+.126,k+.5,12);s,t=polar(r-.126,k+.5,12)
  dash(B,u,v,s,t,.072,.011)
  if k in keys:gem(x,y,.074,.092,SA,.58,n=20)
  else:
   cyl(EB,x,y,.074,.071,.009,n=17)
   wire(GT,x,y,.083,.068,.006,19)
at('score')
group('play','score',(0,0,.174))
medallion(0,0,0,.451,AB)
gear(0,0,.089,.36,32,B)
cyl(MA,0,0,.163,.225,.041,.016,49)
wire(G,0,0,.202,.209,.016)
shape(I,[(-.069,.133),(-.069,-.133),(.152,0)],.204,.02,.005)
group('needle','score',(0,0,.344))
ring(G,0,0,-.012,.463,.041,.041,.008,72)
ring(B,0,0,-.123,.462,.025,.119,.006,72)
shape(G,[(-.028,.456),(-.052,.819),(0,1.315),(.052,.819),(.028,.456)],0,.039,.004)
diamond(R,0,.837,.038,.036,.134)
for d in sides:
 group('stop'+str(d),'score',(.645*d,-1.459,.161))
 gem(0,0,0,.131,SA if d==-1 else MI,.691,n=26)
at('score')
for i in range(12):
 x,y=polar(1.598,i+.25,12)
 stud(x,y,.167,.023)
# Gilded bell-rail at the front of the bird's pedestal
group('bells','lid',(0,-2.314,.481))
plate(RD,0,0,0,3.821,.541,.089,.116,.017)
rim(G,0,0,.048,3.837,.567,.058,.128,.037)
for d in sides:
 post(d*1.689,0,.087,.156,.786,UL)
 pearl(G,d*1.689,0,.914,.093,n=24)
plate(B,0,0,.837,3.714,.23,.076,.087,.014)
plate(G,0,0,.887,3.731,.241,.036,.095,.009)
for j in range(5):
 x=.625*(j-2)
 at('bells')
 lathe(G,x,0,[(.068,.773),(.061,.851),(.073,.894),(.049,.936)],26)
 pearl(MD,x,0,.938,.057,n=15)
 group('chime'+str(j),'bells',(x,0,.807))
 lathe(B,0,0,[(.222,-.53),(.252,-.509),(.246,-.471),(.215,-.45),(.177,-.391),(.167,-.23),(.153,-.157),(.116,-.099),(.051,-.073),(.048,.008)],46)
 for z,r,t in [(-.507,.251,.017),(-.476,.239,.009),(-.422,.195,.009),(-.157,.153,.012),(-.127,.134,.014),(-.061,.072,.013)]:
  wire(G,0,0,z,r,t,44)
 for k in range(12):
  u,v=polar(.171,k,12);pearl(G,u,v,-.369,.022,n=11)
 cyl(ON,0,0,-.535,.221,.016,n=36)
 pearl(G,0,0,-.547,.069,n=16)
 group('tune'+str(j),'chime'+str(j),(0,-.171,-.272),(P,0,0))
 badge(0,0,0,.135,[MD,UL,MA,AB,LA][j])
 rum(j,0,0,.027,.095,I)
 at('bells')
 group('beat'+str(j),'bells',(x-.312,0,.086));shard(SA,0,0,0,.059)
group('beat5','bells',(1.562,0,.086));shard(SA,0,0,0,.059)
# Jewel clasp pinned to the breast
group('pendant','sunbird',(0,1.341,.594))
cyl(D,0,0,-.076,.151,.122,.008,46)
medallion(0,0,0,.181,MA)
for i in range(12):
 x,y=polar(.167,i,12)
 pearl(G,x,y,.073,.029,.017,14)
shard(MD,0,0,.088,.114,.769,18)
wire(G,0,0,.072,.209,.008,56)
for d in sides:
 line(G,curve((0,-.275,.021),(d*.071,-.183,.082),(d*.298,-.173,.04),(d*.196,.051,.071),23),.011,7)
pearl('cream',0,-.276,.022,.033,.029,18)


