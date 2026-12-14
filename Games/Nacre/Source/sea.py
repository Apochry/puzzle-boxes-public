# A receding comb of laminated blue enamel under a crest of porcelain.
at('lid')
coloradd('surge','14798e',.39,.214)
coloradd('brine','50acb1',.33,.225)
coloradd('ripple','8dc6c7',.39,.227)
def vein(m,path,sizes,n=7):
 rows=[];axis=Vector((0,1,0))
 path=[Vector(x) for x in path]
 for i,q in enumerate(path):
  d=(path[min(i+1,len(path)-1)]-path[max(0,i-1)]).normalized()
  if abs(axis.dot(d))>.995:axis=Vector((0,0,1)) if abs(d.z)<.98 else Vector((1,0,0))
  b=d.cross(axis).normalized();axis=b.cross(d).normalized()
  r=sizes(i/(len(path)-1))
  rows.append([tuple(q+r*(axis*cos(T*k/n)+b*sin(T*k/n))) for k in range(n)])
 join(m,rows)
def comb(x,y,z,r,w,h,spin=1,a=0,rich=True):
 phase=sin(12.56*x+2.574*y)*pi
 def place(dx,dy,dz):
  return x+r*dx*spin*cos(a)-w*dy*sin(a),y+r*dx*spin*sin(a)+w*dy*cos(a),z+h*dz
 # Sculpt the curling lip with two splines, then taper it into narrow overlapping fingers.
 edges=[(0,-1,-.009,.87,-.008),(.14,-.552,.133,.631,.033),(.293,-.332,.413,.318,.167),(.486,-.17,.789,.136,.476),(.6,.008,.931,.176,.663),(.71,.295,1,.301,.754),(.83,.549,.91,.408,.742),(.92,.552,.739,.439,.674),(1,.414,.62,.403,.63)]
 sections={}
 def surf(t,b,offset=0):
  c,d=cos(b),sin(b)
  if t not in sections:sections[t]=spline(edges,t)
  u,v,j,k=sections[t]
  fl=.972+.028*cos(b*12+.88*sin(t*4+phase))
  f=(1+c*fl)*.5
  tt=sin(P*t)
  lobe=sin(5*d+phase)+.46*sin(12*d-phase*.36)+.18*sin(23*d+phase*.9)
  amp=1-.216*abs(d)**3-.043*d+.041*lobe
  lean=.137*cos(phase)*tt*tt
  return place((u*f+j*(1-f))*(1-.13*d*d)+tt*(.17*d+.049*lobe)+lean,
    d*(1-.26*t+.049*sin(3*t))+tt*(.091+.083*cos(phase)), (v*f+k*(1-f))*amp+offset)
 steps=42 if rich else 30;ns=64 if rich else 40
 rows=[[surf(i/steps,T*k/ns*spin) for k in range(ns)][::-1] for i in range(steps+1)]
 # Keep normals through the contours of each colour, including the reverse side of the crest.
 limits=[(0,O),(.199,'azure'),(.46,'sea'),(.58,'surge'),(.696,'brine'),(.774,'ripple'),(.857,'spray'),(.923,NA),(1,None)]
 for (start,m),(end,_) in zip(limits,limits[1:]):
  join(m,rows[round(start*steps):round(end*steps)+1],False,False)
 # The two corresponding surfaces meet along the lip.
 for i in range(ns//2):
  geom(NA,[rows[-1][p%ns] for p in [i-1,i,ns-2-i,ns-1-i]],[(0,1,2,3)])
 n=18 if rich else 11
 for j in range(n):
  b=T*j/n
  t0=.026+.023*(j%4);t1=.652+.102*cos(1.71*j+phase)+.064*cos(b)
  m=[Z,G,'azure','brine',G,'surge'][j%6]
  d=min(.018,.014*h) if m!=G else .009
  path=[surf(t,b+.047*sin(4.93*t+phase)) for i in range(26) for t in [t0+(t1-t0)*i/25]]
  vein(m,path,lambda t:d*(.13+sin(pi*t)**.67),6)
 count=10 if rich else 6
 for k in range(count):
  b=-1.48+(k+.5)*2.96/count
  v=phase+4.647*k
  u=.636+.083*cos(v)
  q=[surf(u+(.997-u)*t,b+.052*sin(t*pi+phase)) for i in range(20) for t in [i/19]]
  # sweep a nib of foam off the rolled leading edge, back towards the body
  tail=Vector(q[-1]);direction=(tail-Vector(q[-3])).normalized()
  size=h*(.074+.056*sin(v*1.922))
  for i in range(1,6):
   f=i/5
   q.append(tuple(tail+size*f*direction+Vector((-spin*.028*f*f,.022*cos(v)*f,.024*f**3))*h))
  m=NA if k%3 else 'spray'
  vein(m,q,lambda t:(.004+h*.046*min(1,(t/.34)**.68)*(1-.52*t*t))*(.9+.123*cos(t*8+v)),10)
  pearl(m,*q[-1],.024*h+.004,.027*h+.004,12)
  if k%2==0:
   sub=q[7:13];p=Vector(sub[-1])
   sub+=curve(p,p+Vector((.052*spin,.018,.047))*h,p+Vector((.155*spin,.062,.074))*h,p+Vector((.162*spin,.067,.016))*h,10)[1:]
   vein(NA,sub,lambda t:h*(.008+.022*sin(pi*t)**.62),8)
   pearl(NA,*sub[-1],.018*h,None,11)
  for j in range(3):
   a1=.734+.044*sin(2.118*j+v)
   pt=surf(a1+.059*j,b+.046*cos(2*j+v))
   pearl(NA,*pt,(.042+.017*sin(v+2.1*j))*h,None,12)
 # Lines of thrown spray hang off the outside of the foremost breakers
 if rich:
  for j,b in enumerate([-.96,-.47,.27,.956]):
   pt=Vector(surf(.683+.028*cos(j),b))
   d=.127+.086*cos(phase+j*1.56)
   p=lambda u,v,w:pt+Vector((spin*u,v,w))*h
   tail=curve(pt,p(.063,.031,d),p(.197,-.028,d+.013),p(.251,-.062,d*.49),18)
   vein(G if j==1 else 'ripple',tail,lambda t:h*(.005+.013*(1-t)),8)
   pearl(NA,*tail[-1],.021*h,.024*h,14)
   for k in [8,12]:pearl(NA,*tail[k],.012*h,None,10)

def eddy(x,y,r,dy,start=0,end=T,n=3):
 for j in range(n):
  line(G if not j else TQ,[(x+cos(t)*(r+j*.057),y+sin(t)*(dy+j*.033),.65) for k in range(49) for t in [start+(end-start)*k/48]],.006,5)
for j in range(9):
 y=(j-4)*.428
 for i in range(9):
  x=(i-4)*.808
  if (i-j)%3!=2:
   for k in range(3):bridge(['azure',TQ,E][k],x,y-.19,.646,.338+k*.039,.19,pi-.19,.007,16,5)
for (x,y,rx,ry) in [(2.24,1.33,1.1,.56),(-2.7,-1.31,.85,.65),(-.45,-1.284,1.52,.68),(2.36,-.749,1.21,.824),(-2.5,.862,1,.764)]:
 eddy(x,y,rx,ry,n=4)

# Relief cut from a single billet at either end. Pearl lines are swept along the ridges.
for sg in [-1,1]:
 def water(u,v):
  x=2.021+1.744*u
  y=-2.061+4.122*v
  edge=sin(pi*u)**.583*sin(pi*v)**.544
  a=cos(x*4.21+y*6.81+sg)+.583*cos(y*9.205-3.478*x+u)+.393*sin(y*13.974+x*9.21)
  return x*sg,y,.635+edge*(.139+.062*a+.032*cos(14*x+7*y))
 rows=[[water(k/44,j/104) for k in (range(45) if sg==1 else range(44,-1,-1))] for j in range(105)]
 geom(O,[pt for row in rows for pt in row],[(i,i+1,i+46,i+45) for i in range(45*104) if i%45<44])
 for j in range(12):
  for k in range(3):
   path=[water(.413+.565*t,(j+.77+.187*k+.475*sin(5.3*t+.503*j))/13.09) for i in range(26) for t in [i/25]]
   vein([G,'brine',TQ][k],path,lambda u:(.007+.004*k)*(.08+sin(pi*u)**.618))
  if j%2:beads('spray',path[15:22:2],.019,.85,10)
for x,y,r,w,h,s,a in [
 (-2.739,.076,.983,.859,1.083,1,.117),(-3.174,.908,.585,.604,.76,1,.138),
 (-2.091,-.693,.874,.594,.916,1,-.24),(-2.73,-1.264,.911,.617,.689,1,.19),
 (-1.278,-1.301,.931,.503,.581,1,-.18),(-.586,-1.645,.612,.392,.405,1,0),
 (2.736,-.947,1.033,.632,.854,-1,-.064),(2.143,-1.403,.907,.493,.719,-1,.139),
 (3.186,.173,.592,.654,.827,-1,.164),(1.65,-.507,.846,.466,.453,-1,.03),
 (2.522,1.284,1.061,.681,1.024,-1,-.27),(1.72,1.13,.726,.537,.679,-1,.24),
 (-2.624,1.486,.921,.56,.737,1,.19),(-1.636,1.519,.471,.53,.519,1,-.08)
 ]:comb(x,y,.637,r,w,h,s,a,h>.73)
for x,y,r,w,h,s,a in [(-3.352,-.621,.388,.399,.514,1,-.53),(-2.94,-1.727,.612,.346,.433,1,0),(2.97,-1.61,.623,.504,.532,-1,.163),(1.29,-1.577,.46,.37,.265,-1,.21),(.02,-.824,.694,.383,.414,1,.337),(.754,.228,.494,.483,.467,-1,.287),(-1.187,.157,.694,.392,.521,1,.437)]:comb(x,y,.633,r,w,h,s,a,False)
for s in [-1,1]:
 for i in range(4):
  x=s*(2.95-.368*i);y=-1.794-.049*sin(i*2.137)
  path=[(x+s*(.429*cos(u)-.573),y-.14*sin(u),.663+.283*(1-.118*i)*sin(u)) for u in [k*pi/30 for k in range(31)]]
  line(G,path,.014,7)
  for j in range(6,26,4):pearl(NA,*path[j],.032,None,10)



