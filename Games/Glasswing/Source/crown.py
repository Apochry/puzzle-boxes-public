# A hinged jewel. Stained cells have a curved upper surface and separate bezels
def wing(side,scale=1,live=False):
 def p(x,y,z):return side*x*scale,y*scale,z*scale
 def loop(m,ps,h,t,n=8):line(m,[p(u,v,h) for u,v in ps],t*scale,n)
 def cell(m,path,h,t):
  a=sum(u for u,v in path)/len(path);b=sum(v for u,v in path)/len(path)
  rows=[]
  for e,k in [(.985,0),(1,.4),(.986,.91),(.88,1),(.58,1.14),(.2,1.29),(.04,1.31)]:
   row=[p(a+(u-a)*e,b+(v-b)*e,h+t*k) for u,v in path]
   rows.append(row if side==1 else row[::-1])
  join(m,rows)
 def trace(m,x,y,r,h,n=32):
  loop(m,[(x+cos(k*T/n)*r,y+sin(k*T/n)*r) for k in range(n+1)],h,.013)
 def dot(m,x,y,r,h,d=.032):
  pearl(m,*p(x,y,h),r*scale,d*scale,24)
 def path(*pts,n=13):
  out=[]
  for i in range(0,len(pts)-1,3):out+=curve(*pts[i:i+4],n)[:-1]
  return out
 # Rolled knuckles and tapered straps riveted through the two wing plates.
 for y,reach in [(.38,.264),(.078,.223),(-.224,.308),(-.526,.543)]:
  loop(B,[(0,y-.068),(0,y+.068)],-.011,.04,22)
  shoulder=[(0,y-.051),(reach*.72,y-.044),(reach,y-.026),(reach+.014,y),(reach,y+.026),(reach*.72,y+.044),(0,y+.051)]
  shape(B,[p(x,t,0)[:2] for x,t in shoulder],-.051*scale,.073*scale,.008*scale)
  loop(G,[(.014,y),(reach,y)],-.052,.008,10)
  for xx in [.052,reach]:
   dot(G,xx,y,.023,-.054,.013)
 # upper and lower wing outlines, gold cloisons subdivide the jewel
 for rear in [False,True]:
  trim=G if not live else I
  if not rear:
   outer=path((.045,.064),(.261,.83),(.973,1.375),(1.495,1.311),(1.736,1.221),(1.962,.515),(1.841,.322),(1.799,.281),(1.705,.29),(1.649,.182),(1.584,.115),(1.456,.19),(1.325,.052),(1.217,-.042),(1.149,.023),(1.017,-.062),(.75,-.175),(.422,-.192),(.045,.064))
  else:
   outer=path((.04,-.021),(.469,-.236),(.975,-.244),(1.332,-.142),(1.604,-.16),(1.409,-.771),(1.134,-.86),(1.012,-.918),(1.139,-1.478),(.844,-1.627),(.67,-1.707),(.862,-1.287),(.626,-1.25),(.191,-1.235),(.113,-.604),(.04,-.021))
  # contour must run counterclockwise
  outer.reverse()
  shape(B,[p(x,y,0)[:2] for x,y in outer],-.049*scale,.077*scale,.009*scale)
  shape(Q,[p(x,y,0)[:2] for x,y in outer],.024*scale,.024*scale)
  loop(trim,outer+outer[:1],.048,.027)
  # Engine-turned backs carry a negative relief tracing the front enamel cells.
  loop(G,outer+outer[:1],-.043,.012,8)
  if not rear:
   curves=[
    ((.102,.127),(.348,.839),(.928,1.25),(1.43,1.241)),
    ((.122,.091),(.614,.672),(1.096,1.099),(1.572,1.121)),
    ((.154,.073),(.757,.438),(1.224,.759),(1.725,.872)),
    ((.172,.059),(.717,.189),(1.247,.541),(1.79,.55)),
    ((.178,.039),(.944,.084),(1.203,.315),(1.776,.353)),
    ((.19,.023),(.836,-.087),(1.138,.062),(1.542,.202))]
   colors=[I,M,J,'azure',J]
  else:
   curves=[
    ((.123,-.154),(.573,-.323),(1.126,-.26),(1.396,-.229)),
    ((.121,-.167),(.461,-.414),(.757,-.464),(1.355,-.568)),
    ((.117,-.186),(.492,-.607),(.824,-.722),(1.125,-.744)),
    ((.118,-.195),(.334,-.726),(.764,-.968),(.921,-1.076)),
    ((.105,-.196),(.263,-.764),(.404,-1.047),(.705,-1.124))]
   colors=[J,'azure',F,M]
  pp=[curve(*c,32) for c in curves]
  for k,(u,v) in enumerate(zip(pp,pp[1:])):
   for start,end,mat in [(1,24,colors[k]),(26,31,H if k%2 else J)]:
    outline=u[start:end+1]+v[start:end+1][::-1]
    outline.reverse()
    cell(mat if not live else ['milk',J,'opal','aqua',J][k],outline,.048,.028)
   loop(trim,[u[25],v[25]],.08,.011)
  for row in pp:
   loop(B,row,.056,.014,8)
   loop(trim,row,.074,.012,9)
  for row in pp[::2]:
   loop(G,row[2:-1],-.049,.007,8)
   dot(B,*row[-2],.019,-.051,.009)
  for j in range(0,len(pp)-1,2):
   u,v=pp[j],pp[j+1]
   outline=u[6:25]+v[6:25][::-1]
   shape(N,[p(xx,yy,0)[:2] for xx,yy in outline],-.053*scale,.006*scale)
   loop(B,v[6:25],-.053,.005,7)
  x,y,r=(.812,-.674,.238) if rear else (1.263,.701,.28)
  # Both sides are finished around the through-riveted eyespots.
  cyl(D,*p(x,y,-.057),r*.71*scale,.021*scale,.004*scale,44)
  wire(G,*p(x,y,-.057),r*.69*scale,.008*scale,48,8)
  wire(B,*p(x,y,-.058),r*.49*scale,.006*scale,42,7)
  dot(J if not live else I,x,y,r*.247,-.057,.011)
  for i in range(12):
   dx,dy=polar(r*.585,i,12)
   dot(G,x+dx,y+dy,.011,-.058,.006)
  cyl(B,*p(x,y,.043),r*.921*scale,.039*scale,.006*scale,48)
  for f,m in [(1,G),(.91,N),(.714,G),(.618,R if not live else 'lamp'),(.4,U if not live else 'coral')]:
   cyl(m,*p(x,y,.079+(1-f)*.054),r*f*scale,.018*scale,.006*scale,48)
  dot(Q if not live else I,x,y,r*.322,.134,.039)
  dot(H,x-.028,y+.028,r*.084,.166,.01)
  for i in range(16):
   dx,dy=polar(r*.817,i,16)
   dot(I if i%2 else G,x+dx,y+dy,.014,.107,.012)
  if rear:
   loop(G,curve((.665,-.997),(1.007,-1.079),(.865,-1.43),(.837,-1.525)),.069,.013)
   dot(I,.841,-1.511,.045,.063)
   for i in range(6):dot(I,.27+i*.067,-.773-.322*sin(.21*i),.018,.056,.014)
  else:
   for i in range(7):dot(I,.474+.097*i,-.055-.042*sin(i*pi/6),.021,.065,.017)
def thorax(alive=False):
 for s in [-1,1]:
  path=curve((.063*s,.686,.046),(.185*s,1.49,.18),(.642*s,1.504,.12),(.524*s,1.258,.128),32)
  line(G,path,.018,10)
  pearl(U if alive else R,*path[-1],.059,.056,24)
  for i in range(4,23,2):
   x,y,z=path[i]
   line(B,[(x,y,z),(x+s*.056,y+.026,z+.01)],.009,6)
 for i in range(8):
  y=-.321-i*.13;r=.149-.008*i
  ellipse(G,0,y,.035,r,.123,r*.65)
  ellipse(J if not alive else 'milk',0,y-.038,.06,r*.82,.083,r*.58)
 ellipse(B,0,.281,.066,.184,.369,.145)
 ellipse(G,0,.532,.055,.194,.247,.102)
 ellipse(J if not alive else 'milk',0,.371,.157,.137,.237,.096)
 for s in [-1,1]:
  gem(s*.117,.614,.134,.076,U if alive else R,.75,n=24)
group('crown','foot',(0,0,4.445))
lathe(W,0,0,[(2.941,0),(3.076,.029),(3.081,.095),(3.064,.131),(2.942,.193),(2.886,.269),(2.783,.337),(2.56,.409),(2.461,.441)],172)
for r,z,t,m in [(3.073,.055,.027,G),(3.07,.117,.022,B),(2.929,.211,.027,G),(2.88,.278,.018,B),(2.81,.335,.016,G),(2.539,.423,.027,G)]:
 wire(m,0,0,z,r,t,164,10)
lathe(N,0,0,[(2.785,.33),(2.778,.358),(2.622,.422),(2.51,.431),(2.418,.459)],168)
for i in range(60):
 a=i*T/60;x,y=polar(2.663,i,60)
 ellipse(B,x,y,.402,.066,.102,.019,-a,12,8)
 box(G,x,y,.415,.067,.067,.02,.002,.003,-a+pi/4)
ring(B,0,0,.443,2.486,.173,.056,.012,152)
wire(G,0,0,.494,2.473,.019,148)
wire(G,0,0,.493,2.321,.016,148)
gems(I,0,0,.5,2.397,162,.034)
cyl(N,0,0,.439,2.317,.04,.006,152)
for r in [2.258,2.213]:wire(B,0,0,.481,r,.008,136)
for s in [-1,1]:
 for t in [-1,1]:
  for k in range(3):
   path=curve((s*.09,t*2.08),(s*(.61-.074*k),t*(2.122-.147*k)),(s*(.93-.16*k),t*(1.706-.094*k)),(s*(1.399-.254*k),t*(1.546-.074*k)),24)
   foliage([G,F,B][k],path,.479,.059,.043,G)
  for k in range(5):
   a=.168+.124*k;pearl(I,s*2.151*sin(a),t*2.151*cos(a),.485,.022,.019,12)
 bloom(0,1.843*s,.488,.292,6,I,B,0)
 cyl(D,2.101*s,0,.48,.077,.03,n=28);screw(2.101*s,0,.51,.048)
# The sequence stamped in the four recesses
for i in range(4):
 x=(-.923 if i%2==0 else .923);y=.463 if i<2 else -.569
 # group medallion recessed flush
 n,m=flowers[sequence[i]]
 for a in range(n):
  dx,dy=polar(.161,a,n)
  ellipse(m,x+dx,y+dy,.483,.091,.147,.017,-T*a/n,18,10)
  line(G,[(x+dx*1.28,y+dy*1.28,.501),(x+dx*.66,y+dy*.66,.502)],.009,6)
 gem(x,y,.483,.073,I,.27,n=16)
 for k in range(i+1):pearl(I,x+(k-i/2)*.118,y-.401,.488,.044,.033,16)
# The butterfly is riveted into a cast saddle on the top plate.
cyl(B,0,0,.465,.226,.15,.017,48)
wire(G,0,0,.496,.224,.017,48)
for s in [-1,1]:
 for k in range(0,9,2):
  y=.531-k*.151
  box(B,.331*s,y,.473,.081,.085,.081,.012,.02)
  box(D,.242*s,y,.474,.214,.083,.035,.008,.02)
group('moth','crown',(0,0,.608))
thorax()
for s in [-1,1]:
 at('moth')
 line(B,[(s*.331,-.739,-.011),(s*.331,.591,-.011)],.018,14)
 for i in range(0,9,2):
  y=.531-i*.151
  line(D,[(s*.331,y-.068,-.011),(s*.331,y+.068,-.011)],.035,24)
 group('wing'+str((s+1)//2),'moth',(s*.331,0,-.011))
 wing(s,.928)
 # The hinge straps follow the same pitch as the fixed knuckles.
 for (key,metal),(points,faces) in buf.items():
  if key==part:
   for idx,(x,y,z) in enumerate(points):points[idx]=(x,y/.928,z+.011)
group('lock','moth',(0,0,.008))
cyl(B,0,0,.029,.237,.135,.025)
wire(G,0,0,.164,.215,.017,48)
cyl(E,0,0,.161,.196,.02,.007)
for s in [-1,1]:
 cyl(Q,.072*s,0,.179,.042,.009,.002,24)
 wire(G,.072*s,0,.187,.052,.009,28)
 gem(0,.136*s,.184,.025,I,.42,n=14)

