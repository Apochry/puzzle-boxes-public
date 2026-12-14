# The load path: mitred drawer runners, gilded drop feet and captive pantographs.
for d in sides:
 # Each drawer slide is fixed at the back and floats on paired steel channels.
 group('drawerTrack'+str(d),'trunk',(d*2.587,-1.879,.994))
 plate(K,0,0,0,.257,1.909,.124,.034,.008)
 for u in sides:
  plate(B,u*.091,0,.104,.058,1.93,.071,.028,.006)
  screw(0,u*.86,.128,.037)
 group('runnerBack'+str(d),'drawer',(d*2.58,0,0))
 plate(D,0,1.023,.011,.182,1.714,.169,.053,.009)
 plate(G,0,1.029,.162,.139,1.671,.022,.038,.006)
 for h in [1.314,1.556,1.797]:screw(0,h,.183,.043)
 # Fluted pedestal plungers are normally flush with the upper bearing.
 for j in sides:
  group('boot'+str(d)+'_'+str(j),'tower'+str(d),(d*.47,j*2.556,.825))
  lathe(B,0,0,[(.232,0),(.255,.025),(.253,.092),(.228,.117),(.162,.139),(.107,.223),(.11,.549),(.155,.593),(.24,.628),(.25,.787),(.227,.954)],46)
  for z,r,t in [(.026,.239,.021),(.091,.253,.011),(.131,.185,.014),(.206,.12,.016),(.521,.114,.016),(.603,.176,.021),(.644,.249,.017),(.789,.253,.021)]:wire(G,0,0,z,r,t,47)
  cyl(MA,0,0,.233,.117,.265,.009,40)
  cyl(MD,0,0,.672,.256,.086,.009,40)
  for i in range(14):
   x,y=polar(.117,i,14);line(G,[(x,y,.233),(x,y,.492)],.009,5)
   x,y=polar(.256,i,14);pearl(G,x,y,.711,.018,n=9)
 # cover strapping on cheeks of the central box
 face('upright'+str(d),'trunk',d*P,3.543,1.591)
 plate(RD,0,0,-.014,5.644,1.41,.028,.054)
 contour(B,0,0,.013,5.55,1.35,.053,.016)
 contour(G,0,0,.014,5.467,1.291,.051,.008)
 for u in sides:
  for w in sides:ivy(1.787*u,.561*w,.017,.556,-u,-w,GT,CA,0)
 rosette(0,0,.017,.476,12,GT,VI,0)
 wire(B,0,0,.019,.543,.011,57)
 for i in range(6):
  x=(i-2.5)*.917
  diamond(GT,x,0,.031,.056,.087)
 for u in sides:
  name='cross'+str(d)+'_'+str(u)
  group(name,'case',(d*3.47,u*2.188,1.673),(P,0,pi if d<0 else 0))
  # X travels toward the tower. Z is the material stack of the crossed straps.
  a=math.acos(.113/1.027)
  for i in range(4):
   for q in sides:
    key=name+'a'+str(i)+'_'+str(q)
    layer=q*d*(-u)
    group(key,name,((i+.5)*.113,0,layer*.031),(0,0,q*a))
    plate(B if layer==1 else D,0,0,-.027,1.124,.097,.054,.047,.009)
    for v in sides:
     plate(MA if layer==1 else G,v*.245,0,layer*.026-.003,.317,.046,.006,.021,.002)
     for r in [.094,.366]:stud(v*r,0,layer*.027,.017,G)
   group(name+'pin'+str(i),name,((i+.5)*.113,0,0))
   cyl(D,0,0,-.081,.066,.162,.008,23)
   for v in sides:
    wire(G,0,0,v*.079,.061,.009,26)
    pearl(MD,0,0,v*.086,.043,.021,14)
  for i in range(5):
   for q in sides:
    group(name+'end'+str(i)+'_'+str(q),name,(i*.113,q*1.027*sin(a)/2,0))
    cyl(D,0,0,-.091,.052,.182,.009,18)
    for v in sides:
     cyl(G,0,0,v*.092-.017,.061,.034,.005,21)
     pearl(D,0,0,v*.112,.029,.009,11)
  for j in range(2):
   group(name+'guide'+str(j),name,(.452*j,0,-.115))
   plate(G,0,0,-.025,.139,1.209,.052,.056)
   plate(ON,0,0,.019,.073,1.123,.016,.036,.006)
   for q in sides:screw(0,q*.552,.033,.023)
 # Lower bushings and locking shoes
 at('plinth')
 for u in sides:
  plate(MA,4.557*d,u*2.241,.817,2.022,.478,.039,.061,.009)
  plate(G,4.557*d,u*2.241,.841,1.915,.377,.027,.049,.008)
  plate(ON,4.557*d,u*2.241,.856,1.84,.272,.019,.037,.007)
# Light seal around the side of the lid.
at('trunk')
for d in sides:
 box(W,d*3.488,0,3.934,.096,4.77,.043,.007)
 box(G,d*3.537,0,3.911,.027,4.81,.041,.007)

# Three nested bearing tracks under each overhanging leaf
for d in sides:
 for q in sides:
  at('tower'+str(d))
  plate(D,-d*.986,2.347*q,3.693,.177,.251,.247,.046,.012)
  for k in range(2):
   name='outrigger'+str(d)+'_'+str(q)+'_'+str(k)
   group(name,'trunk',((2.584+1.944*k)*d,2.34*q,3.793+.071*k))
   plate(D,0,0,0,1.993,.168,.073,.033)
   plate(G,0,0,.026,2.015,.176,.031,.029,.007)
   for u in sides:screw(u*.855,0,.064,.043)
  at('door'+str(d))
  plate(B,1.638*d,2.298*q,-.019,2.91,.096,.033,.033)
 # Heavy retractable journals, one on either side of the folio.
 group('housing'+str(d),'trunk',(d*3.362,2.978,3.891),(-P,0,0))
 plate(D,0,0,-.464,.386,.724,.528,.078)
 ring(B,0,0,.036,.169,.036,.048,.007,34)
 for i in range(4):
  group('bearing'+str(d)+'_'+str(i),'housing'+str(d),(0,0,.02*i))
  r=.151-.025*i
  ring([K,B,MA,B][i],0,0,-.814,r,.022,.926,.007,41)
  for y in [.011,.088]:wire(G,0,0,y,r,.011,42)
 group('sled'+str(d),'housing'+str(d),(0,0,.157))
 plate(G,0,-.145,-.079,.182,.525,.193,.071,.021)
 plate(D,0,-.36,-.196,.288,.073,.558,.026,.012)
 for u in sides:stud(0,-.112+u*.155,.119,.039,G)
 gem(0,0,.11,.051,MD,n=18)
at('lid')
for d in sides:
 plate(B,d*3.362,.007,-.047,.261,5.423,.056,.037,.008)
 plate(K,d*3.362,.007,-.051,.172,5.399,.022,.032)

# Nested bronze pivot and nine overlapping, individually moving primaries.
for d in sides:
 at('wing'+str(d))
 cyl(B,d* .336,-.768,-.289,.069,.412,.012,32)
 wire(G,d* .336,-.768,-.271,.071,.009,32)
 for j in range(9):
  t=j/8
  k='flight'+str(d)+'_'+str(j)
  group(k,'wing'+str(d),(d* .336,-.768,-.239+.018*j),(0,0,d*(-4.49+.188*t)))
  length=.829+.107*sin(pi*t)-.059*t
  ctrl=[(0,0,0),(.38*length,-.011,0),(.688*length,.098,0),(length,.012,0)]
  pennon(ctrl,.081,[SP,PL,LA,CO,KF,VI,BT,MA,E][j],G,.014)
  for q in sides:
   p=curve(*ctrl,21)[3:-2]
   line(GT,[(x,y+.032*sin(pi*u/(len(p)-1))*q,z+.012) for u,(x,y,z) in enumerate(p)],.0036)
  pearl(MI,.819*length,.044,.012,.023,.009,13)
  if d<0:reflect_x(k)
# An overlapping plate closes the upper rail mortise when the casing is locked.
for d in sides:
 face('skirt'+str(d),'trunk',d*P,3.491,4.14)
 plate(AB,0,0,-.047,4.825,.38,.076,.038)
 for q in sides:dash(GT,-2.379,.122*q,2.379,.122*q,.032,.014)
 filigree(0,0,.034,4.659,13,.089,GT,MI,0)

