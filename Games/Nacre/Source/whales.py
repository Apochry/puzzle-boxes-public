# Enamel cetaceans. Cross-sections use local longitudinal, lateral and vertical axes.
# The tapered tail stock climbs back up to the split lip of each fluke.
bodyProfile=[
 (-3.064,.641,.008,.006),(-3.043,.641,.144,.071),(-2.976,.634,.294,.142),
 (-2.812,.585,.457,.258),(-2.514,.515,.587,.432),(-2.091,.427,.699,.575),
 (-1.506,.288,.762,.712),(-.899,.164,.781,.793),(-.419,.021,.746,.772),
 (.346,-.156,.586,.637),(.914,-.333,.436,.487),(1.427,-.512,.279,.311),
 (1.807,-.549,.184,.214),(2.112,-.458,.138,.174),(2.32,-.274,.115,.164),
 (2.493,-.019,.105,.135),(2.584,.046,.087,.082),(2.636,.091,.012,.023)]
def waterline(x):
 return spline([(-3.07,.232),(-2.758,.079),(-2.12,-.102),(-1.79,-.071),(-1.454,-.203),(-.75,-.423),(.6,-.682),(1.61,-.744),(2.636,-.31)],x)[0]
def skin(x,a,h=0):
 z,w,r=spline(bodyProfile,x)
 v=sin(a)
 return x,(w+h)*cos(a),z+(r+h)*v
def flank(x,a,s,h=0):
 x,y,z=skin(x,a,h)
 return x,s*y,z
def hide(scale,child):
 # Build the dark upper and pale pleated underside against one shared seam.
 xs=[-3.064+5.700*(.5-.5*cos(pi*j/142)) for j in range(143)]
 for under,count in [(False,52),(True,62)]:
  verts=[];faces=[]
  for i,x in enumerate(xs):
   a=waterline(x)
   for k in range(count+1):
    t=k/count
    b=pi-a+(pi+2*a)*t if under else a+(pi-2*a)*t
    h=(.009+.011*cos((t-.5)*T*22))*sin(pi*t)**.8*max(0,min(1,(.704-x)*.74,(x+3.04)*2.71)) if under else 0
    verts.append(skin(x,b,h))
    if i and k:
     p=len(verts)-1
     faces.append((p-count-2,p-count-1,p,p-1))
  geom(('shell' if not child else 'nacre') if under else ('whale' if not child else 'azure'),verts,faces)
 for x in [-3.061,2.627]:pearl(G,x,0,spline(bodyProfile,x)[0],.034,.038,14)
 # A chamfered inset mouth line, with chased ventral pleats which converge near the tail.
 for s in [-1,1]:
  q=[flank(x,waterline(x),s,.009) for x in xs]
  line(G,q,.013,9)
  line(D,[flank(x,waterline(x)+.031,s,.003) for x in xs[:57]],.022,10)
  line(G,[flank(x,waterline(x)+.063,s,.006) for x in xs[:52]],.009,9)
  for k in range(1,11):
   path=[]
   for j in range(49):
    t=j/48;x=-2.992+.127*(k/10)**2+(3.227-.63*(1-k/10)**2)*t
    a=waterline(x);b=a-(a+P)*k/11
    path.append(flank(x,b,s,.012))
   line('bone' if k%4 else B,path,.009 if k%4 else .007,7)
  # Enamel rostral bosses, sunk into curved seats.
  for j in range(8):
   x=-2.945+.153*j
   p=flank(x,waterline(x)+.182+.048*cos(j),s,.003)
   pearl(B,*p,.044,.036,18);pearl(G,*flank(x,waterline(x)+.182+.048*cos(j),s,.019),.032,.027,16)
  for j in range(10):
   x=-2.928+j*.125
   pearl(G,*flank(x,1.277+.074*sin(j*.56),s,.001),.021,.026,14)
  # The eye sits to the rear of the lip.
  x=-1.604;b=.129
  cx,cy,cz=flank(x,b,s,.007)
  for r,m in [(.166,D),(.137,G),(.093,'glass'),(.078,INK)]:
   offset=.012+(.166-r)*.603
   ellipse(m,cx,cy+s*offset,cz,r,r*.404,r*.913,0,40,20)
  # A bevelled limbal ring and a silver catchlight set just above the pupil.
  for u in range(22):
   a=u*T/22
   line(G if u%3==0 else Z,[(cx+r*cos(a),cy+s*.081,cz+r*.92*sin(a)) for r in [.079,.093]],.0036,5)
  pearl(NA,cx-.021,cy+s*.101,cz+.032,.023,.018,16)
  pearl(NA,cx+.021,cy+s*.111,cz+.012,.008,.009,10)
  path=[]
  for j in range(33):
   u=j/32;xx=-1.982+u*.841;bb=.106+.29*sin(u*pi)**.77-.126*u
   path.append(flank(xx,bb,s,.013))
  line(G,path,.014,8)
  # Inlaid stars and fine joining wires, wrapped to the body in surface coordinates.
  rng=random.Random(94+s)
  motes=[(-.812,.549),(-.44,.316),(-.146,.584),(.268,.747),(.643,.428),(.99,.689),(1.421,.332)]
  for (x0,a0),(x1,a1) in zip(motes,motes[1:]):
   path=[flank(x0+(x1-x0)*t,a0+(a1-a0)*t,s,.004) for t in (i/12 for i in range(13))]
   line(G,path,.0055,6)
  for j,(xx,b) in enumerate(motes):
   pearl(AU,*flank(xx,b,s,.003),.046,.045,18)
   pearl(Z if j%2 else I,*flank(xx,b,s,.025),.032,.033,16)
   if j in (1,4):
    for u in [0,1]:
     line(G,[flank(xx+(1-u)*i*.107,b+u*i*.217,s,.004) for i in [-1,-.6,0,.6,1]],.007,7)
  for j in range(106 if not child else 56):
   xx=rng.uniform(-1.207,2.21)
   b=rng.uniform(waterline(xx)+.116,1.408)
   rad=rng.uniform(.005,.018)
   pearl(rng.choice([Z,G,NA,'mica']),*flank(xx,b,s,.001),rad,rad,9)
  # Curved ribbons of fragmented abalone wrap over the back, with no projecting edges.
  if not child:
   for j in range(5):
    for k in range(11):
     x=-1.117+.209*k+.081*j
     a=.786+.115*j+.118*sin(3.625*x+.52*j)
     dx=.06+.036*rng.random();da=.019+.022*rng.random()
     if j<2 and k in [3,4,5,6]:continue
     q=[flank(x+dx*u,a+da*v+.059*u,s,.004) for u,v in [(-1,0),(-.48,.583),(.126,1),(.839,.25),(1,0),(.051,-.865),(-.65,-.282)]]
     geom(rng.choice(['swell','sea','ocean','azure','mica']),q,[tuple(range(7)) if s>0 else tuple(reversed(range(7)))])
  # The edge of a lacquer panel curves from shoulder to belly.
  for k in range(3):
   line(AU,[flank(x,.78-.498*k+.319*sin(t*pi)-1.147*t,s,.005) for j in range(39) for t in [j/38] for x in [.812+.817*t+.139*k]],.008,6)
 for x in [1.757,1.836,2.306]:
  line(B,[skin(x,i*T/44,.002) for i in range(45)],.009,8)
 # Paired brass breathing slots.
 z=spline(bodyProfile,-1.36)
 for s in [-1,1]:
  ellipse(B,-1.36,.091*s,z[0]+z[2]-.006,.139,.066,.025,-.21*s,28,14)
  ellipse(INK,-1.36,.091*s,z[0]+z[2]+.01,.094,.033,.017,-.21*s,30,14)
 # Curved dorsal fin with a metal piping cap.
 def tip(t):
  xx,ww,ht=spline([(0,.686,.24,.179),(.27,.841,.196,.179),(.66,1.062,.112,.082),(1,1.29,.006,.011)],t)
  return xx,ww,ht,.021+.464*t+.171*sin(pi*t)
 rows=[]
 for k in range(33):
  x,r,h,z=tip(k/32)
  rows.append([(x+r*cos(j*T/28),h*sin(j*T/28),z) for j in range(28)])
 join('whale' if not child else O,rows)
 line(G,[(x-r,0,z) for j in range(33) for x,r,h,z in [tip(j/32)]],.013,8)

def fin(side,tail,child):
 # A loft with a filleted leading edge, swept tips and a scalloped trailing edge.
 # Values are x of leading and trailing edges, lateral distance, height and thickness.
 if tail:
  profile=[(0,2.338,2.793,0,-.115,.064),(.1,2.381,2.927,.14,-.014,.085),(.31,2.436,3.128,.411,.093,.082),
   (.53,2.57,3.22,.742,.184,.066),(.817,2.882,3.297,1.081,.324,.042),(1,3.384,3.391,1.356,.541,.007)]
 else:
  profile=[(0,-1.421,-.786,.544,-.051,.116),(.19,-1.327,-.578,.834,-.198,.106),(.414,-1.035,-.21,1.139,-.468,.103),
   (.652,-.463,.153,1.321,-.652,.068),(.839,.061,.549,1.478,-.796,.041),(1,.854,.871,1.533,-.886,.007)]
 origin=(2.472,0,0) if tail else (-1.103,side*.609,-.079)
 def point(t,a,h=0):
  x0,x1,y,z,d=spline(profile,t)
  w=(1-cos(a))*.5
  u=sin(t*pi)**.687
  x=x0+(x1-x0)*w
  x+=u*((.021 if tail else .043)*sin(11*pi*t)*w**6-.033*(1-w)**8*sin(t*10*pi)**4)
  if tail:
   z+=.096+(w-.5)*.192*(1-t**5)+side*y*.423+.043*u*sin(w*pi)
  else:
   z+=.204*(w-.5)*(1-t**5)+.036*u*sin(w*pi)
   if side>0:
    z-=.042*t;y-=t*.39
  return (x-origin[0],y*side-origin[1],z-origin[2]+(d+h)*sin(a))
 m='whale' if not child else 'azure'
 for upper in [True,False]:
  verts=[];faces=[]
  for k in range(55):
   for j in range(19):
    verts.append(point(k/54,(j/18+(0 if upper else 1))*pi))
    if j*k>0:
     p=len(verts)-1;q=(p-20,p-19,p,p-1)
     faces.append(q if side>0 else q[::-1])
  geom(m if upper else 'nacre',verts,faces)
 # Rolled piping closes each leading and trailing edge at the same tip.
 for a in [0,pi]:line(G,[point(k/54,a) for k in range(55)],.013,9)
 last=[point(1,j*T/36) for j in range(36)]
 geom(G,last,[tuple(range(36)) if side>0 else tuple(reversed(range(36)))])
 pearl(G,*point(1,P),.016,.018,14)
 if not child:
  for j in range(16):
   t=.237+.039*j
   c=.836+.37*cos(12*t)
   line('mica',[point(t+.009*sin(a),a,.006) for a in [.15,.24,.306 if j%4 else .49]],.005,6)
 for j in range(3):
  path=[point(t,.337+j*.282+t*(.63+.08*j),.003) for i in range(34) for t in [.103+i*.026]]
  line('swell' if j==1 else G,path,.011 if j==1 else .007,7)
 for k in range(9):
  u=.098+.097*k;rr=.036*(1-.51*u)
  pearl(NA,*point(u,2.488,.005),rr,rr*.733,14)
 for k in range(1,5):
  line(AU,[point(i*.024,k*.419+pi,.004) for i in range(38)],.006,6)
def animal(child=False):
 scale=.348 if child else 1
 name='calf' if child else 'singer'
 at(name);hide(scale,child)
 for s in [-1,1]:
  group(name+'Fin'+str(s),name,(-1.103*scale,.609*s*scale,-.079*scale),(s*.176 if child else 0,0,0))
  fin(s,False,child)
 group(name+'Tail',name,(2.472*scale,0,0))
 for s in [-1,1]:fin(s,True,child)
 if child:
  for (nm,m),(v,f) in buf.items():
   if nm.startswith(name):
    for i,(x,y,z) in enumerate(v):v[i]=(scale*x,scale*y,scale*z)
# The pivot is on a double standard. The two gold cheeks take the bearing.
group('singer','lid',(-.116,-.202,2.157),(0,.057,0))
animal()
at('lid')
for s in [-1,1]:
 x,y=-.116,-.202+s*.246
 lathe(B,x,y,[(.218,.624),(.221,.753),(.172,.832),(.136,.886),(.099,1.11),(.098,1.39),(.139,1.503),(.139,1.587)],48)
 for h,r in [(.791,.196),(1.06,.116),(1.328,.101)]:wire(G,x,y,h,r,.013,40)

