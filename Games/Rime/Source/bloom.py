# Concealed lift bed, triangular drives and seven enamel snowdrops
for d in [-1,1]:
 for v in [-1,1]:
  group('lift%d%d'%(d,v),'case',(3.51*d,2.003*v,1.406))
  column(0,0,0,.216,.656)
  cyl(K,0,0,.62,.114,.232)
group('garden','case',(0,0,2.734))
for i in [-1,1]:
 for j in [-1,1]:cyl(B,3.51*i,2.003*j,-1.287,.115,1.31)
box(W,0,0,-.481,8.092,5.022,.453,.053,.119)
box(B,0,0,-.063,8.081,5.044,.098,.022,.13)
box(E,0,0,.017,7.963,4.923,.101,.023,.134)
frame(G,0,0,.122,7.821,4.79,.018,.142)
frame(B,0,0,.126,7.669,4.636,.011,.16)
for x in [-1,1]:
 for y in [-1,1]:
  sprig(2.421*x,2.015*y,.133,x*1.095,0,.714)
  sprig(x*3.514,1.715*y,.134,0,-1.186*y,.747)
  sprig(x*2.168,y*1.822,.144,.729*x,-.896*y,.884)
  mount(R,3.566*x,2.066*y,.131,.131)
for i in range(3):
 x,y=polar(1.008,i+.25,3)
 cyl(D,x,y,.115,1.25,.101,.015,84)
 ring(B,x,y,.213,1.224,.055,.018,.005,84)
 ticks(G,x,y,.227,1.214,84,.021,.077,.012,3)
# identifiers. Coloured and shaped so all seven can be read without colour.
flower=['shell','rose','amber','ice','iris','celadon','peach']
def glyph(x,y,z,j,r):
 if j==0:snow(x,y,z,r,'shell')
 else:star(flower[j],x,y,z,r,.024,j+2,.5 if j==2 else 0,.521)
def budxy(i):return (0,0) if i==6 else polar(1.637,i,6)
for i in range(7):
 x,y=budxy(i)
 at('garden')
 cyl(K,x,y,.236,.701,.024,.006,64)
 ring(G,x,y,.257,.683,.064,.021,.006,60)
 ring('fir',x,y,.269,.629,.133,.031,.009,56)
 a=i*T/6 if i!=6 else pi
 for g in [i,(i+3)%7]:
  group('legend%d_%d'%(i,g),'garden',(x,y,.313))
  for n in range(3):
   t=a+(n-1)*T/3
   glyph(.577*sin(t),.577*cos(t),0,g,.086)
 group('bud'+str(i),'garden',(x,y,.273))
 lathe(G,0,0,[(.489,0),(.492,.042),(.349,.073),(.251,.134),(.209,.228),(.295,.272)],44)
 ring('garnet',0,0,.041,.441,.075,.031,.007,44)
 for j in range(8):
  a=T*j/8;u,v=polar(.329,j,8)
  pearl(B,u,v,.099,.067,.069,12)
 cyl('fir',0,0,.26,.307,.057)
 cyl(B,0,0,.315,.264,.138)
 for j in range(8):
  group('leaf%d_%d'%(i,j),'bud'+str(i),(0,0,.274),(0,0,T*j/8))
  # folded, chased petals. Pivot outward about a local X hinge
  path=[(.18,.0,.064),(.27,.11,.121),(.306,.265,.133),(.237,.381,.087),(.134,.435,.006)]
  rows=[]
  for b,c,w in smoothpath(path,5):
   rows.append([(w*cos(t),b+.044*sin(t)-.03*cos(t)**2,c) for t in np.linspace(0,T,12,endpoint=False)])
  join(flower[i],rows)
  line(G,[(0,b+.045,c) for b,c,w in smoothpath(path,4)],.011)
  line('foil',[(w*.966,b-.025,c) for b,c,w in smoothpath(path,4)],.008)
 group('heart'+str(i),'bud'+str(i),(0,0,.47))
 cyl(G,0,0,-.091,.213,.081,.009)
 cyl('velvet',0,0,-.013,.188,.019,.006)
 lathe(B,0,0,[ (.105,-.18),(.112,.018),(.066,.04),(.056,.173),(.081,.197),(.143,.219),(.148,.243)],30)
 cyl('garnet',0,0,.24,.131,.017,.004,32)
 wire(G,0,0,.252,.141,.014,32)
 glyph(0,0,.268,i,.11)
 at('bud'+str(i))
 for j in range(12):
  x,y=polar(.137,j,12)
  line(G,[(x*.46,y*.46,.406),(x,y,.49),(x,y,.562)],.007,6)
  pearl('lamp',x,y,.558,.022,.043,12)
# clock signs sit to the sides, on three captive pop-up flags
for j,(x,y,n) in enumerate([(-2.871,.606,4),(-2.871,-.604,9),(2.91,.604,7)]):
 group('tablet'+str(j),'garden',(x,y,.134))
 cyl(D,0,0,0,.486,.069)
 wire(G,0,0,.067,.466,.029)
 cyl('black',0,0,.069,.426,.014)
 crest(j,0,.135,.112,.181)
 roman(n,0,-.156,.123,.149)
 group('lidlet'+str(j),'tablet'+str(j),(0,.429,.151))
 cyl('garnet',0,-.429,0,.422,.069)
 ring(G,0,-.429,.053,.406,.033,.021)
 snow(0,-.429,.082,.264,G)
 line(G,[(-.22,0,.001),(.22,0,.001)],.049,16)
 group('reverse'+str(j),'lidlet'+str(j),(0,-.429,0),(pi,0,0))
 cyl(E,0,0,0,.377,.017,.006,48)
 wire(G,0,0,.014,.388,.019)
 wire(B,0,0,.017,.299,.009)
 beads(G,0,0,.016,.332,32,.016)
 crest(j,0,0,.038,.23)
for i in range(3):
 x,y=polar(1.637/math.sqrt(3),i+.25,3)
 group('drive'+str(i),'garden',(x,y,.272))
 cyl(G,0,0,0,.245,.121)
 cyl(R,0,0,.109,.212,.069)
 for k in range(3):
  t=T*k/3
  arc(I,0,0,.186,.127,t+.209,t+1.613,.012,12)
  a=t+.233;u=.125*cos(a);v=.125*sin(a)
  shape(I,[(u+.053*cos(b),v+.053*sin(b)) for b in [a-H,a-H+2.25,a-H-2.25]],.187,.019)
group('release','garden',(2.91,-.604,.131))
gear(0,0,0,.451,18)
mount('amber',0,0,.05,.201)
crest(1,0,0,.22,.116)

