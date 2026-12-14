# The travelling city — a collapsible brass shadow theatre carried within the loom
city=json.load(open('city.json'))
at('stage')
plate(W,0,1.59,-.006,7.078,3.225,.034,.051,.012)
plate(B,0,1.587,.022,6.953,3.148,.036,.081,.009)
plate(N,0,1.587,.049,6.791,3.048,.041,.071,.009)
contour(G,0,1.587,.089,6.844,3.071,.069,.013)
for d in sides:
 plate(W,d*3.474,1.584,.016,.129,3.2,.51,.036,.012)
 plate(B,d*3.476,1.584,.346,.144,3.163,.091,.032)
 for k in range(14):
  stud(d*3.463,.159+k*.214,.434,.034)
 box(AB,0,1.597+d*1.583,.028,6.844,.061,.496,.007)
 # Anchor brackets with swept feet
 for end in sides:
  plate(G,3.42*d,1.595+end*1.549,.374,.176,.138,.148,.027)
  screw(3.422*d,1.595+end*1.549,.517,.039)
# central bolt flips out as the pull tab for the folio
group('fob','loom',(0,1.401,.182))
plate(D,0,0,-.04,.701,.211,.07,.053)
plate(G,0,0,.023,.529,.182,.139,.072)
plate(RD,0,-.016,.152,.476,.129,.034,.051)
for i in range(3):diamond(I,(i-1)*.115,-.019,.186,.041,.037)
for d in sides:
 group('hinge'+str(d),'stage',(2.679*d,.044,.557),(0,P,0))
 for j in range(5):
  z=j*.219-.544
  cyl(D,0,0,z,.125,.214,.009,28)
  cyl(B,0,0,z+.029,.13,.148,.009,28)
  wire(G,0,0,z+.059,.128,.008,29)
 for u in sides:pearl(G,0,0,.556*u,.098,.052,22)
# Ground, with piano clips and rolling-knuckle hinges
group('floor','folio',(0,0,0),(pi,0,0))
plate(AB,0,-1.587,0,6.797,3.119,.039,.061,.011)
contour(G,0,-1.587,.041,6.727,3.047,.053,.012)
for u in sides:
 contour(GT,u*2.982,-1.598,.044,.624,2.886,.103,.009)
for j in range(16):
 x=(j-7.5)*.389
 if abs(x)>.955:
  gild(x,-2.893,.046,.191,.147,.008,GT)
  rosette(x,-2.895,.053,.127,6,GT,MI,0)
def miniature(i,x,h,r,t):
 # Silver roofs and light spilling from individual horseshoe arches
 e=h*[.509,.405,.739][t]
 for y,w in [(e*.057,.956),(e*.992,.91)]:
  plate(G,x,y,.011,2*w*r,.018,.014,.006,.002,3)
 for d in sides:
  dd=r*[.454,.781,.777][t]
  dash(GT,x+d*dd,.007,x+d*dd,e,.016,.009)
  if t!=2:
   y0=h*[.724,.612][t]
   trace(G,[(x+d*r*w,y0+(h-y0)*p) for w,p in [(.749,.041),(.833,.177),(.827,.314),(.576,.561),(.289,.714),(.024,.991)]],.02,.01)
   trace(GT,[(x+d*r*w,y0+(h-y0)*p) for w,p in [(.404,.014),(.566,.237),(.412,.489),(.061,.928)]],.019,.007)
 rows=3 if e>.491 else 2
 for k in range(rows):
  n=1 if t==0 else 3
  for l in range(n):
   u=x+r*.468*(l-(n-1)/2);y=e*(k+.147)/rows
   w=r*(.536 if t==0 else .329)
   pts=arch(u,y,w,e*.713/rows,0,6)
   shape(ON,pts,.016,.008)
   shape(FL if (k+l+i)%3 else TO,arch(u,y+.011,w*.713,e*.713/rows-.022,0,5),.023,.006)
   loop(GT,pts,.026,.004,5)
 if t!=2:
  for k in range(-2,3):
   y=e+.147*(h-e)
   dash(G,x+r*k*.225,y,x+r*k*.225,y+h*.085,.022,.008)
  sparkle(x,h*.855,.017,r*.22)
for i in range(4):
 name='scenery'+str(i);v=city['depth'][i];z=city['floor'][i]
 at('floor')
 for d in sides:
  at('floor')
  # Guide rail through the axle
  x=d*2.509
  plate(D,x,-v,.036,.347,.164,z-.028,.062,.018)
  plate(B,x,-v,z-.069,.367,.184,.073,.063,.012)
  group('cast'+str(i)+'_'+str(d),'floor',(d*2.986,-v,.047))
  plate(D,0,0,0,.511,.342,.065,.085,.013)
  plate(G,0,0,.057,.471,.304,.039,.074,.007)
  plate(MA,0,0,.091,.416,.248,.028,.061,.006)
  shape(I,[(x*d,y) for x,y in [(-.096,.089),(.124,0),(-.096,-.089),(-.037,0)]],.119,.013,.003)
  for k in range(7):
   stud((k-3)*.063,-.226,.006,.017,G)
  group('scalePin'+str(i)+'_'+str(d),'cast'+str(i)+'_'+str(d),(0,-.226,.009))
  pearl(MI,0,0,0,.025,n=12)
 group('axle'+str(i),'floor',(0,-v,z),(0,P,0))
 cyl(B,0,0,-2.632,.034,5.264,.008,19)
 for d in sides:
  for k in range(3):cyl(G,0,0,d*(2.429+.051*k)-.021,.062,.043,.009,22)
 group(name,'floor',(0,-v,z),(pi,0,0))
 # Each fretwork is fixed to a sliding tube.
 group('sleeve'+str(i),name,(0,0,0),(0,P,0))
 cyl(MA,0,0,-1.891,.045,3.782,.006,18)
 at(name)
 for l,p in enumerate(city['flats'][i]):
  x,h,r,t=city['towns'][i][l]
  shape([MA,MD,LA,'aubergine'][i],p,-.013,.028,.003)
  loop(G,p,.016,.008,5)
  miniature(i,x,h,r,t)
  plate(G,x,.009,-.031,r*1.892,.071,.068,.029,.008)
at('floor')
plate(D,0,-2.976,.04,2.039,.235,.043,.076,.009)
plate(B,0,-2.976,.078,1.978,.063,.016,.024)
for i in range(5):stud((i-2)*.385,-2.977,.092,.035)
for d in sides:
 group('cast4_'+str(d),'floor',(d*1.21,-2.96,.059))
 badge(0,0,0,.139,RD)
 shape(I,[(x*d,y) for x,y in [(-.067,.066),(.081,0),(-.067,-.066),(-.031,0)]],.027,.013)
group('wick','floor',(0,-3,.072))
lathe(G,0,0,[(.131,.011),(.138,.042),(.072,.066),(.038,.172),(.098,.191),(.091,.209)],31)
pearl(FL,0,0,.265,.078,.092,20)
for i in range(6):
 x,y=polar(.082,i,6)
 line(G,[(x,y,.185),(x,y,.341),(x*.227,y*.227,.373)],.008,6)
pearl(G,0,0,.369,.033,n=17)

