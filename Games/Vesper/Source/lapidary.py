# VESPER | Champlevé, pierced stone, niello, zellij
for k,c,m,r in [
 (G,'ffd180',.89,.221),(B,'cc863c',.84,.32),(D,'824328',.82,.36),(C,'d76c38',.81,.292),
 (E,'07685a',.45,.208),(N,'162036',.32,.238),(I,'fce5b4',.17,.293),(W,'581916',.07,.331),
 (R,'b32536',.43,.214),('velvet','45112b',.03,.72),('leather','231428',.13,.5),
 ('lapis','1343a0',.44,.206),('ultra','13296e',.39,.236),('neel','1a77b2',.49,.217),
 ('malachite','07473f',.47,.25),('mint','41cead',.38,.21),('viridian','009c90',.43,.23),
 ('brick','7c2023',.33,.293),('aubergine','300f23',.25,.298),('amethyst','784190',.33,.21),
 ('carnelian','df4927',.39,.21),('madder','a31b2c',.36,.249),('poppy','f87153',.39,.239),
 ('saffron','e69924',.51,.193),('topaz','ff9826',.09,.21),('flame','ffdb7f',.02,.18),
 ('haze','875690',.27,.29),('apricot','ffb279',.23,.31),('almond','e3b380',.25,.29),
 ('slate','202139',.6,.274),('onyx','0c0d17',.35,.29),('ebony','20101a',.19,.317),
 ('tulip','bc1953',.46,.198),('gilt','ddaa63',.65,.337),('antique','af6634',.7,.346),
 ('glass','87c7cc',.15,.137),('cream','fff8d0',.07,.208),('tea','452236',.3,.381)]:
 coloradd(k,c,m,r)
LA='lapis';UL='ultra';BL='neel';MA='malachite';MI='mint';VI='viridian';RD='brick';AB='aubergine';AM='amethyst';CA='carnelian';MD='madder';PF='poppy';SA='saffron';TO='topaz';FL='flame';ON='onyx';EB='ebony';GT='gilt';AT='antique'
sides=[-1,1]
def path2(ctrl,n=16):
 return [v for i in range(0,len(ctrl)-1,3) for v in curve(*ctrl[i:i+4],n)[:-1]]+[ctrl[-1]]
def loop(m,pts,z,t=.01,n=6):line(m,[(*p,z) for p in pts+pts[:1]],t,n)
def strip(m,p,q,z,d,b=.003):
 # carefully milled inset following two parametric paths
 assert len(p)==len(q)
 if (Vector(p[1])-Vector(p[0])).cross(Vector(q[0])-Vector(p[0]))<0:p,q=q,p
 b=min(b,d*.45)
 rows=[]
 for a,c in zip(p,q):
  dx,dy=(Vector(c)-Vector(a)).normalized()*b
  rows.append([(*a,z),(*c,z),(*c,z+d-b),(c[0]-dx,c[1]-dy,z+d),(a[0]+dx,a[1]+dy,z+d),(*a,z+d-b)])
 join(m,rows)
def arch(x,y,w,h,flute=0,steps=16):
 # y = sill height
 s=h-w*.53
 def pt(u):
  a=u*P;scale=1-.081*abs(sin(pi*u*flute))
  return (.5*w*scale*cos(a),s+w*scale*(.405*sin(a)+.125*u**7))
 a=[(w/2,0)]+[pt(j/steps) for j in range(steps+1)]
 return [(x-u,y+v) for u,v in a]+[(x+u,y+v) for u,v in a[-2::-1]]
def mihrab(x,y,z,w,h,m=ON,f=3,trim=G,extra=True):
 pts=arch(x,y,w,h,f,24)
 shape(m,pts,z,.024,.003)
 loop(trim,pts,z+.019,.019,7)
 if extra:
  loop(B,arch(x,y-.04,w+.103,h+.091,f,24),z+.011,.018)
  loop(G,arch(x,y+.043,w-.126,h-.103,f,24),z+.026,.008)
def diamond(m,x,y,z,w,h,d=.013,b=.002):
 shape(m,[(x,y+h),(x+w,y),(x,y-h),(x-w,y)],z,d,b)
def gild(x,y,z,w,h,t=.012,m=G):
 loop(m,[(x,y+h),(x+w,y),(x,y-h),(x-w,y)],z,t)
def rosette(x,y,z,r=1,petals=8,m=G,c=MI,detail=1):
 for i in range(petals):
  a=T*i/petals
  v=.52*r;w=.365*r*min(1,6/petals)
  if detail>0:ellipse(m,x+v*cos(a),y+v*sin(a),z+.026*r,.48*r,w,.153*r,a,10,6)
  else:shape(m,[(x+u,y+v) for dx,dy in [(.13,0),(.69,-.73*w/r),(.98,0),(.69,.73*w/r)] for u,v in [radial(r*dx,r*dy,a)]],z,.011)
 if detail>0:gem(x,y,z+.08*r,.325*r,c,.48,n=16)
 else:cyl(c,x,y,z+.009,r*.299,.01,.002,12)
def shard(m,x,y,z,r,d=.69,n=10):
 cyl(D,x,y,z-.012,r*1.123,.018+r*.08,.007,24)
 wire(G,x,y,z+.1*r,.998*r,r*.091,34)
 join(m,[[(x+s*r*cos(a),y+s*r*sin(a),z+h*r*d) for j in range(n) for a in [(j+da)*T/n]] for s,h,da in [(.96,0,0),(.96,.27,0),(.737,.77,.5),(.49,.92,0)]])
def rum(i,x,y,z,t,m=G,detail=1):
 # Four emblems pressed into the same steel dies throughout the machine
 if i==0: # sun
  star(m,x,y,z,t,.012,8,f=.57);cyl(m,x,y,z+.009,.41*t,.012,.002,24)
 if i==1: # moon
  p=[(x+t*cos(a),y+t*sin(a)) for a in [.89+j*(T-1.78)/24 for j in range(25)]]
  p+=[(x+t*(.61+.782*cos(a)),y+t*.782*sin(a)) for a in [1.546+j*3.19/20 for j in range(19,0,-1)]]
  shape(m,p,z,.014)
 if i==2: # blossom
  rosette(x,y,z,t,5,m,m,0)
 if i==3:diamond(m,x,y,z,.7*t,t,.015)
 if i==4: # open chevron
  shape(m,[(x+t*a,y+t*b) for a,b in [(-1,-.71),(0,.81),(1,-.71),(0,-.113)]],z,.013)
 if i==5: # tear
  shape(m,[(x+t*.79*cos(u)*(1-.53*sin(u)),y+t*sin(u)) for u in [T*j/27 for j in range(27)]],z,.015,.002)
def ivy(x,y,z,s=1,flip=1,vert=1,mat=GT,color=MI,detail=1):
 def cv(points):return [(x+u*s*flip,y+v*s*vert) for u,v in points]
 path=cv([(0,0),(.28,.31),(.272,.855),(.745,.769),(1.014,.72),(.921,.36),(.705,.449),(.612,.488),(.658,.618),(.73,.585)])
 band(mat,path,z,.012*s,6,11)
 pearl(mat,*path[-1],z,.029*s,.023*s,10)
 for i,p in enumerate([[(.09,.131),(.19,.347),(.026,.37),(.033,.58)],[(.13,.192),(.24,.37),(.51,.256),(.622,.367)],[(.243,.409),(.4,.55),(.452,.49),(.56,.648)],[(.316,.54),(.347,.725),(.138,.759),(.278,.967)],[(.357,.62),(.414,.841),(.534,.96),(.802,.986)]]):
  leaf(curve(*cv(p),11 if detail else 7),z,.051*s,.024*s,color if i%2 else mat)
  if detail:band(G,cv(p),z+.016*s,.005*s,5,8)
 if detail:rosette(*cv([(.99,.878)])[0],z,.093*s,6,G,color,1)
def filigree(x,y,z,width,n,h=.123,m=GT,c=VI,detail=1):
 dx=width/n
 for i in range(n):
  px=x+(i+.5-n*.5)*dx
  gild(px,y,z,dx*.49,h,h*.063,m)
  if detail:
   diamond(c,px,y,z-.006,.176*dx,.725*h,.017)
   gild(px,y,z+.01,.176*dx,.72*h,.006,G)
   star(I,px,y,z+.01,h*.394,.007,4)
  else:diamond(c,px,y,z-.005,.147*dx,.42*h)
  stud(px-dx/2,y,z,.214*h,m)
def counted(x,y,z,n,r=.026,m=I,dx=.086):
 for i in range(n):cyl(m,x+dx*(i-(n-1)/2),y,z,r,.009,.002,14)
def post(x,y,z,r,h,m=E,decor=1):
 def turn(c,coords):
  lathe(c,x,y,[(r*a,z+h*b) for a,b in coords],32)
 turn(m,[(.68,0),(.66,.14),(.62,.66),(.59,.77),(.63,1)])
 for l in [0,1]:
  def foot(mt,pts):turn(mt,[(a,l+(1-l*2)*b) for a,b in (pts if not l else pts[::-1])])
  foot(D,[(1.1,0),(1.1,.03),(.879,.034),(.77,.08),(.95,.086),(.91,.099),(.64,.107)])
  foot(B,[(.98,.022),(1.137,.028),(1.137,.037),(.899,.046),(.88,.062),(.995,.069),(.98,.075),(.849,.08),(.712,.109),(.72,.12)])
  for rr1,ht in [(.966,.083),(.748,.109),(.719,.141)]:
   wire(G,x,y,z+h*(l+(1-l*2)*ht),r*rr1,.086*r,32)
 if decor:
  for n in range(10):
   a=n*T/10
   line(G,[(x+r*b*cos(a),y+r*b*sin(a),z+h*t) for t,b in [(.109,.66),(.62,.618),(.765,.59),(.899,.613)]],.047*r,5)
replicas=[]
def repeat(new,source,parent,pos,rot=(0,0,0)):
 group(new,parent,pos,rot)
 replicas.append((new,source))
