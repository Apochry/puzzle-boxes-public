# The four extracted movements supply a common gear train
train=json.loads(open('train.json',encoding='utf-8-sig').read())
def wheel(teeth,metal=G):
 r=teeth*.013
 def contour(v,z):
  out=[]
  for j in range(teeth):
   for p,h in [(-.5,-1),(-.351,-1),(-.292,-.747),(-.224,.283),(-.139,1),(.139,1),(.224,.283),(.292,-.747),(.351,-1)]:
    a=(j+p)*T/teeth
    out.append(((r+h*.017+v)*cos(a),(r+h*.017+v)*sin(a),z))
  return out
 def annulus(d,z):
  return [(cos(a)*d,sin(a)*d,z) for j in range(teeth*9) for a in [(j-4.5)*T/(9*teeth)]]
 join(metal,[contour(-.004,0),contour(0,.007),contour(0,.043),contour(-.005,.049),annulus(r-.047,.049),annulus(r-.053,.042),annulus(r-.053,0)],True)
 wire(D,0,0,.049,r-.032,.005,60)
 for i in range(6):
  a=i*T/6
  path=curve(radial(.042,0,a),radial(r*.33,r*.13,a),radial(r*.557,r*.073,a),radial(r-.041,-.018,a),12)
  ribbon(B,path,.025,.016,.018)
  ribbon(G,path,.044,.007,.005,False,5)
 ring(B,0,0,0,.066,.028,.054,.006,28)
 wire(G,0,0,.054,.053,.009,36)
for i,(x,y,t,a) in enumerate(train):
 group('stud'+str(i),'canopy',(x,y,3.842))
 cyl(B,0,0,0,.081,.014,.003,24)
 cyl(S,0,0,.009,.034,.097,.005,24)
 if i in [0,5]:
  group('fixed'+str(i),'stud'+str(i),(0,0,.022),(0,0,a))
  wheel(t,B)
  gem(0,0,.074,.071,R if not i else J,.41,n=18)
 else:
  cyl(G,0,0,.104,.036,.009,.002,20)
  wire(G,0,0,.006,.099,.005,32)
at('canopy')
for j in range(4):
 x,y=radial(1.367,1.367,j*P)
 group('catch'+str(j),'canopy',(x,y,3.931),(0,0,j*P))
 box(G,-.084,-.084,.017,.396,.091,.018,.008,.042,pi/4)
 cyl(B,-.203,-.203,.024,.054,.023,.006,24)
 screw(-.203,-.203,.047,.028)
# Components on the back. The frame convention keeps the top by the maker's crest.
for j in range(4):
 n='back'+str(j)
 group(n,'panel'+str(j),(0,1.361,0),(0,pi,0))
 box(D,0,0,.0,2.551,2.673,.021,.009,.107)
 box(N,0,0,.017,2.427,2.562,.014,.007,.107)
 swage(G,0,0,.032,2.45,2.58,.104,.015)
 swage(B,0,0,.032,2.345,2.475,.166,.007)
 for s in [1,-1]:
  for u in [1,-1]:
   screw(1.07*s,1.132*u,.033,.041)
   x=s*.979;y=u*1.06
   curl(B,[(x,y),(s*.888,u*.788),(s*1.129,u*.38),(.702*s,.479*u)],.042,.014)
   foliage(F,curve((x,y),(.648*s,.85*u),(.656*s,1.3*u),(.372*s,1.093*u)),.039,.048,.026)
   foliage(G,curve((x,y),(.916*s,.862*u),(.661*s,.86*u),(.566*s,.923*u)),.039,.044,.022)
  for i in range(7):
   y=(i-3)*.089
   box(B,1.014*s,y,.043,.178,.024,.018,.006,.009)
  gem(.772*s,.588*s,.035,.097,flowers[j][1],.49,n=16)
  gear(.329*s,.733*s,.034,.157,12,B)
  gear(.582*s,.761*s,.034,.094,10,G)
  box(G,.419*s,.735*s,.11,.432,.074,.021,.008,.029,.11)
  for pos in [.323,.582]:screw(s*pos,.74*s,.131,.023)
  # The bearing plate is flush at its outer edge
  cyl(D,-.586*s,.617*s,.032,.205,.019,.005,42)
  for r in [.105,.124,.142,.161,.183]:wire(B,-.586*s,.617*s,.057,r,.008,34,5)
  gem(-.586*s,.617*s,.057,.083,I,.49,n=16)
  for u in [1,-1]:
   curl(G,[(.403*s,.234*u),(.512*s,.166*u),(.785*s,.146*u),(.816*s,.373*u)],.051,.018)
  gem(.658*s,0,.036,.088,J,n=16)
 cyl(K,0,0,.023,.484,.028,.008,62)
 wire(G,0,0,.047,.484,.019,64)
 ticks(B,0,0,.053,.461,48,.014,.065,.006,3)
 wire(B,0,0,.052,.389,.008,52)
 cyl(B,0,0,.052,.038,.09,.006,20)
 topology=[16,24,12,20]
 group('cog'+str(j),n,(0,0,.063))
 wheel(topology[j])

