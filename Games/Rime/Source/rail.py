# Night train. Both through rails and sprung movable points.
for k,d in enumerate([-1,1]):
 par='track'+str(k)
 group(par,'case',(d*2.026,0,4.872))
 box(W,0,0,-.197,4.052,5.055,.236,.047,.062)
 box(B,0,0,.014,4.05,5.053,.088,.016,.049)
 box('garnet',0,0,.092,4.047,5.02,.049,.008,.057)
 frame(G,0,0,.148,3.987,4.942,.018,.091)
 box(N,-d*.396,0,.129,3.234,4.644,.039,.011,.06)
 for i in range(2):
  j=2*k+i
  x=d*1.57
  y=-d*(.887-.636*i)
  group('stop'+str(j),par,(x,y,.156))
  medallion(0,0,0,.269,N)
  roman(j+1,0,0,.107,.189)
 for i in [-1,1]:
  at(par)
  box(D,d*1.553,i*2.27,.149,.693,.283,.069,.021,.074)
  for u in [-1,1]:screw(d*1.553+u*.228,i*2.27,.216)
 group('pull'+str(k),par,(d*1.566,d*.584,.164))
 box(B,0,0,0,.464,.816,.039,.016,.09)
 box(E,0,0,.034,.395,.765,.039,.016,.071)
 for i in [-1,1]:arrow(0,i*.143,.085,.143,1 if k else 3)
 group('start'+str(k),par,(d*1.536,d*1.679,.142))
 cyl(B,0,0,0,.313,.083)
 cyl(E if not k else R,0,0,.072,.272,.03)
 wire(G,0,0,.094,.26,.019)
 if not k:shape('lamp',[(-.095,-.13),(-.095,.13),(.159,0)],.103,.024,.005)
 else:
  arc(I,0,0,.119,.129,-1,3.951,.024)
  arrow(.128,-.034,.119,.095,0)
 # A row of clips secures the edge to the carriage.
 at(par)
 for v in [-1,1]:
  for a in range(6):
   x=(a-2.5)*.591
   box(G,x,v*2.344,.16,.289,.09,.029,.009,.016)
   box(K,x,v*2.345,.188,.202,.043,.013,.004)
 # The departure platform and catch rail
 at(par)
 for w in [-.066,.066]:line(G,[(d*1.137,-d*1.588+w,.241),(d*1.831,-d*1.588+w,.241)],.017)
 box(K,d*1.825,-d*1.588,.171,.065,.376,.129,.016)
for i in range(24):
 x,y=grid(i,6,4,1.059)
 k=int(x>0)
 x-=(2*k-1)*2.026
 par='track'+str(k);at(par)
 cyl(K,x,y,.168,.518,.028,.006,48)
 for d in range(4):
  for v in [-1,1]:
   pos=lambda r:(x+r*sin(d*H)+v*.066*cos(d*H),y+r*cos(d*H)-v*.066*sin(d*H),.234)
   line(G,[pos(.453),pos(.533)],.013)
 mat=E if i in art['points'] else 'blued'
 edge=G if i in art['points'] else 'rhodium'
 group('switch'+str(i),par,(x,y,.197))
 cyl(mat,0,0,0,.482,.03,.012,56)
 if i in art['points']:
  ring(edge,0,0,.024,.48,.025,.021,.004,44)
  ticks(B,0,0,.041,.46,36,.018,.043,.011,3)
 else:wire(edge,0,0,.032,.471,.011,40)
 if not art['rails'][i]:
  for j in range(2):
   for d in [-1,1]:
    line(S,[(t if j else d*.066,d*.066 if j else t,.051) for t in [-.48,.48]],.014)
 else:
  # Meridian approaching from the west curves north. Opposite ends are paired.
  for j in [-1,1]:
   a=H if j<0 else -H
   x0,y0=-.472*j,.472*j
   for d in [-1,1]:arc(G if i in art['points'] else S,x0,y0,.052,.472+d*.066,a,a+H,.016,18)
   for p in np.linspace(a+.223,a+H-.223,4):
    box('foil',x0+.472*cos(p),y0+.472*sin(p),.034,.21,.029,.016,.003,0,p)
 if i in art['stops']:
  group('station'+str(i),par,(x,y,.255))
  medallion(0,0,0,.142,R)
  roman(art['stops'].index(i)+1,0,0,.078,.093)
 elif i in art['flip']:
  # vermilion blades indicate a spring switch
  cyl(R,0,0,.036,.149,.048)
  for j in [-1,1]:arrow(.065*j,0,.091,.072,2 if j==1 else 0,I)
 elif i in art['points']:screw(0,0,.031,.075)
 if i in art['flip'] and i in art['stops']:
  at('switch'+str(i))
  for j in [-1,1]:arrow(-.22*j,.22*j,.054,.079,2 if j==1 else 0,'rose')
group('train','case',(-3.535,1.588,5.209))
# green enamel locomotive
box(D,0,0,0,.481,.206,.052,.009,.038)
box(R,-.129,0,.046,.169,.234,.09,.014,.022)
for i in range(3):
 for d in [-1,1]:
  pearl(G,(i-1)*.135,d*.108,.044,.045,.045)
for d in [-1,1]:
 for u in [-1,1]:cyl(G,-.128+u*.067,d*.09,.12,.014,.094,.004,12)
box(E,-.124,0,.209,.21,.278,.037,.013,.031)
cyl(B,.146,0,.122,.038,.103)
cyl(G,.146,0,.21,.054,.029)
pearl('lamp',.242,0,.084,.033,.034)
group('boiler','train',(-.052,0,.102),(0,H,0))
cyl(E,0,0,0,.087,.279)
for z in [.022,.097,.209,.262]:cyl(G,0,0,z,.092,.016,.004,24)

