# Retaining collar, armature and three notched brass tumblers
group('collar','foot',(0,0,4.007))
ring(K,0,0,.396,2.978,.062,.046,.004,168)
cyl(K,0,0,0,3.135,.096,.024,156)
ring(W,0,0,.078,3.147,.218,.322,.023,156)
for z,r,m,t in [(.035,3.147,G,.035),(.106,3.141,B,.011),(.328,3.144,G,.014),(.381,3.133,B,.035),(.403,3.064,G,.023)]:
 wire(m,0,0,z,r,t,176,9)
ring(N,0,0,.129,3.152,.053,.174,.006,166)
for i in range(96):
 a=i*T/96
 if i%24 in [0,1,23]:continue
 x,y=polar(3.161,i,96)
 ellipse(G,x,y,.215,.055,.018,.071,-a,12,8)
ring(B,0,0,.323,3.042,.131,.084,.017,156)
ring(N,0,0,.38,2.989,.103,.035,.009,152)
ticks(G,0,0,.42,2.971,120,.014,.072,.009,5)
# cutaways in the guide surface, projections on the rim
for j in range(4):
 a=j*P
 at('collar')
 box(D,*radial(0,-3.171,a),.021,.537,.363,.391,.029,.067,a)
 box(B,*radial(0,-3.224,a),.395,.489,.312,.05,.016,.081,a)
 for s in [1,-1]:
  screw(*radial(s*.177,-3.266,a),.447,.031)
  line(G,[(*radial(s*.134,-r,a),.102) for r in [.618,2.656]],.015,7)
 # A thin gilded hasp on a riveted vertical pivot
 group('dog'+str(j),'collar',(*radial(0,-3.25,a),.416),(0,0,a))
 cyl(B,0,0,.014,.126,.438,.015,40)
 cyl(N,0,0,.134,.127,.152,.006,44)
 for h in [.144,.272,.313]:wire(G,0,0,h,.127,.008,44)
 # Raised shoe bears on the rolled lid instead of cutting into its slope.
 cyl('leather',0,.393,.382,.079,.056,.009,32)
 wire(G,0,0,.092,.128,.016,36)
 box(G,0,.19,.429,.314,.586,.09,.025,.12)
 box(N,0,.196,.515,.223,.49,.023,.01,.099)
 for u in [-1,1]:box(G,.049*u,.244,.535,.028,.123,.019,.005,.01,-u*.536)
 gem(0,0,.514,.117,R,n=24)
 screw(0,.374,.535,.044)
 face('clasp'+str(j),'collar',a,3.354,.213)
 gem(0,0,0,.143,J,.56,n=28)
 at('collar')
 # pair of dovetail rails cast into each radial guide
 for s in [-1,1]:
  box(G,*radial(s*.176,-2.596,a),.096,.046,.15,.236,.011,.012,a)
  box(G,*radial(s*.171,-.77,a),.095,.046,.367,.194,.012,.017,a)
 group('bolt'+str(j),'collar',(0,0,0),(0,0,a))
 box(B,0,-2.63,.118,.241,.404,.183,.023,.048)
 box(G,0,-2.626,.291,.239,.411,.043,.014,.059)
 box(N,0,-2.62,.332,.186,.381,.024,.012,.068)
 gem(0,-2.706,.357,.083,I,.45,n=22)
 for w in [-1,1]:box(G,w*.031,-2.53,.357,.029,.118,.019,.006,.009,w*.58)
 # tongue extends below the collar's foundation via bolt dogs on the underside
 group('pawl'+str(j),'collar',(0,0,0),(0,0,a))
 box(B,0,-3.19,-.142,.305,.154,.291,.018,.042)
 box(G,0,-3.27,-.118,.241,.033,.183,.011,.031)
 for s in [-1,1]:screw(.089*s,-3.166,.051,.021)
 at('door'+str(j))
 box(B,0,2.864,.083,.378,.135,.062,.014,.055)
 for s in [-1,1]:screw(.12*s,2.866,.14,.029)
at('collar')
cyl(D,0,0,.09,.491,.182,.024,72)
cyl(N,0,0,.249,.459,.047,.019,72)
wire(G,0,0,.296,.426,.024,64)
gems(I,0,0,.30,.361,24,.018)
group('hub','collar',(0,0,.293))
gear(0,0,0,.302,20)
gem(0,0,.084,.143,J,.415,n=28)
# Portals leave a narrow floor ring. The upper rail is broken only at the exit teeth
notches=[[0,5,8],[0,4,9],[0,3,7,10]]
for k,r in enumerate([2.107,1.642,1.177]):
 group('ring'+str(k),'collar',(0,0,0))
 slots=notches[k];mat=[E,'garnet','azure'][k];half=.159/r
 ring(D,0,0,.095,r+.213,.425,.021,.004,160)
 for i,v in enumerate(slots):
  l=(slots+[slots[0]+12])[i+1]
  a=v*T/12+half;b=l*T/12-half
  arc(B,r+.214,.428,.117,.191,a,b,.017,12*(l-v))
  arc(mat,r+.172,.344,.29,.032,a+.009,b-.009,.009,12*(l-v))
  for d in [-.186,.186]:arc(G,r+d+.009,.018,.304,.021,a,b,.006,12*(l-v))
  for u in [a+.034,b-.034]:
   x,y=polar(r,u,T);box(G,x,y,.325,.047,.261,.021,.009,.016,-u)
  for h in range(v,l):
   x,y=polar(r,h+.5,12)
   screw(x,y,.32,.059)
   for u in [1,-1]:
    xx,yy=polar(r,h+.5+u*.202,12)
    box(G,xx,yy,.323,.062,.062,.018,.004,.008,-(h+.5+u*.202)*T/12+pi/4)
   if h!=v:
    x,y=polar(r,h,12)
    for d in [-1,0,1]:
     xx,yy=polar(r,h+.059*d,12)
     box(B,xx,yy,.319,.029,.22,.03,.007,.009,-(h+.059*d)*T/12)
 # initial positions handled at runtime

