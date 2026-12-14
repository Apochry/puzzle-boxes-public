# VESPER | Cabinetmaker's carcase. X span, Y away from player, Z vertical.
group('table')
lathe(W,0,0,[(11.87,-1),(12.11,-.46),(12.23,-.33),(12.39,-.29),(12.47,-.17),(12.4,-.04),(12.29,-.018)],192)
cyl('leather',0,0,-.025,12.19,.026,.01,220)
for r,w in [(5.83,.012),(6.37,.008),(6.396,.012),(9.85,.013),(10.04,.012),(10.1,.031),(11.55,.021),(11.64,.008),(11.96,.017),(12.24,.032)]:
 wire(AT,0,0,-.002,r,w,264)
ticks(AT,0,0,.0012,10,300,.014,.1,.004,5)
for j in range(48):
 a=T*j/48
 for d in sides:
  q=curve(*[(r*sin(a+t*d),r*cos(a+t*d),.003) for r,t in [(10.15,0),(10.72,.005),(10.91,.114),(11.46,0)]],16)
  line(AT,q,.008)
 for i,r in enumerate([6.14,10.83]):
  x,y=polar(r,j,48)
  star(AT,x,y,.0016,[.115,.266][i],.006,8,f=.39)
  cyl(EB,x,y,.0068,[.046,.109][i],.004,0,16)
  star(AT,x,y,.009,[.04,.098][i],.003,4)
group('case')
group('plinth','case')
for s in sides:
 for t in sides:
  x=s*5.06;y=t*2.38
  lathe(D,x,y,[(.39,.017),(.433,.043),(.414,.099),(.363,.111),(.267,.15),(.271,.221),(.37,.302),(.48,.33),(.49,.38)],56)
  for rr1,h,th in [(.397,.039,.029),(.361,.108,.016),(.269,.178,.021),(.37,.289,.014),(.468,.32,.034)]:
   wire(G,x,y,h,rr1,th,56)
  for j in range(18):
   a=j*T/18;ellipse(B,x+.315*cos(a),y+.315*sin(a),.213,.071,.042,.097,a,10,6)
for m,w,d,z,h,r,b in [(D,11.56,6.19,.345,.122,.22,.041),(G,11.52,6.164,.451,.042,.19,.013),(W,11.36,6.05,.485,.19,.16,.027),(B,11.37,6.06,.66,.042,.16,.009),(K,11.48,6.145,.699,.074,.186,.019),(G,11.5,6.15,.754,.034,.19,.01),(ON,11.32,6,.787,.039,.13,.005)]:
 plate(m,0,0,z,w,d,h,r,b,9)
for j in range(4):
 a=j*P
 face('socle'+str(j),'plinth',a,5.68 if j%2 else 3.025,.57)
 width=5.69 if j%2 else 11
 filigree(0,0,.003,width,17 if j%2 else 33,.074,GT,CA,0)
group('trunk','case')
# west & east drawers enter two lined rebates. core is solid between them.
plate(W,0,0,.812,7.09,5.72,.166,.088,.021)
plate(B,0,0,.938,7.1,5.717,.049,.075)
# A drawer pocket at the front extends 1.97, with a solid rear stop.
plate(W,0,1.02,.977,7.09,3.67,.629,.052)
for s in sides:box(W,s*3.147,-1.835,.966,.802,2.032,.69,.013)
plate(W,0,0,1.558,7.09,5.715,.46,.039)
plate(EB,0,0,1.998,7.096,5.68,.385,.041)
# horizontal layer of the two trays: z 2.40 ... 3.46. Rails front & back.
box(W,0,0,2.369,.43,5.67,1.091)
for s in sides:
 box(W,0,s*2.614,2.36,7.09,.488,1.126)
 for z in [2.415,3.383]:
  box(B,0,2.364*s,z,7.093,.058,.042)
# Recess in middle houses the rising sun below the uppermost shutter pair.
# solid timber floor above side trays, with metal edging
plate(K,0,0,3.447,7.097,5.712,.073,.036)
plate(AB,0,0,3.505,7.095,5.7,.066,.035)
for s in sides:
 box(W,0,s*2.628,3.509,7.09,.455,.807 if s<0 else .569,.016)
 if s>0:
  box(W,0,2.628,4.07,6.509,.455,.219,.01)
  for t in sides:box(W,t*3.477,2.628,4.07,.134,.455,.234,.009)
 box(W,s*3.388,0,3.511,.313,4.82,.44,.014)
 box(B,0,s*2.641,4.258,7.096 if s<0 else 6.49,.467,.059)
 box(G,0,s*2.862,4.21,7.088 if s<0 else 6.49,.047,.036)
 box(ON,0,s*2.399,3.964,7.09 if s<0 else 6.49,.048,.336)
 box(G,0,s*2.37,4.027,7.08,.055,.042)
# Center rails for the retreating canopy
for d in sides:
 for j,(w,dz,start,l) in enumerate([(.138,.089,2.638,.422),(.127,.076,1.325,2.93),(.102,.07,0,5.47)]):
  group('track'+str(d)+'_'+str(j),'trunk',(d*3.337,start,4.081+j*.084))
  plate([D,B,G][j],0,0,0,w,l,dz,w*.26,.011)
  for end in sides:stud(0,end*(l*.5-.12),dz,.031)
group('lid','case',(0,0,4.32))
for m,w,d,z,h,r,b in [(K,7.078,5.81,0,.066,.117,.012),(G,7.081,5.849,.049,.042,.129,.01),(W,6.99,5.769,.087,.196,.127,.02),(B,7.038,5.809,.266,.061,.15,.016),(D,7.086,5.881,.316,.088,.182,.021),(G,7.07,5.87,.386,.034,.184,.008),(MA,6.957,5.757,.416,.067,.169,.018)]:
 plate(m,0,0,z,w,d,h,r,b,8)
for j in [0,2]:
 face('apron'+str(j),'lid',j*P,2.884,.18)
 filigree(0,0,.002,6.704,22,.081,G,MI,0)
at('lid')
for w,d,r,t,m in [(6.82,5.65,.18,.016,G),(6.72,5.55,.17,.008,B),(6.29,5.16,.18,.012,GT)]:
 contour(m,0,0,.484,w,d,r,t,9)
for u in sides:
 for v in sides:
  ivy(3.07*u,2.508*v,.488,1.17,-u,-v,G,VI)
  rosette(3.23*u,2.648*v,.489,.129,8,G,CA)
 for j in range(19):
  rosette((j-9)*.336,u*2.68,.484,.081,6,GT,SA if j%2 else MI,0)
 for j in range(15):
  rosette(u*3.27,(j-7)*.336,.484,.083,6,GT,MI if j%2 else CA,0)
# oval dais bearing sunbird
group('dais','lid',(0,0,.48))
lathe(D,0,0,[(1.91,0),(1.98,.026),(1.97,.084),(1.82,.113),(1.75,.181),(1.772,.264),(1.881,.294),(1.928,.356),(1.91,.384)],128)
for r,z,t,k in [(1.969,.042,.026,G),(1.883,.11,.012,B),(1.792,.153,.027,G),(1.807,.285,.019,G),(1.924,.352,.021,G),(1.813,.399,.018,G),(1.788,.406,.015,B)]:
 wire(k,0,0,z,r,t,132)
cyl(UL,0,0,.37,1.857,.033,.008,128)
for j in range(40):
 a=T*j/40
 x,y=polar(1.816,j,40)
 ellipse(G,x,y,.212,.139,.084,.076,-a,14,8)
 x,y=polar(1.885,j,40)
 ellipse(VI if j%2 else MD,x,y,.214,.088,.036,.047,-a,12,8)
 x,y=polar(1.677,j,40)
 diamond(GT,x,y,.402,.048,.062)
# Towers and the pull-out frames. Actuated parts are separate hierarchies.
def dome():
 lathe(RD,0,0,[(.77,0),(.78,.067),(.637,.106),(.615,.372),(.739,.399),(.733,.448)],68)
 for r,h,t,m in [(.779,.042,.026,G),(.647,.114,.024,B),(.632,.361,.021,G),(.737,.421,.023,G)]:
  wire(m,0,0,h,r,t,76)
 for i in range(16):
  a=T*i/16
  x,y=polar(.643,i,16)
  ellipse(FL,x,y,.237,.077,.027,.1,-a,14,9)
  x,y=polar(.655,i+.5,16)
  cyl(B,x,y,.117,.034,.245,.008,12)
  for h in [.13,.342]:cyl(G,x,y,h,.054,.023,.005,14)
 prof=[(0,.611),(.073,.697),(.176,.752),(.275,.776),(.369,.772),(.514,.719),(.64,.625),(.746,.489),(.844,.306),(.941,.147),(1.084,.046)]
 def p(t,a,l):
  r=spline(prof,t)[0]*(1+.033*cos(16*a))+l
  return (r*cos(a),r*sin(a),t+.442)
 for i in range(16):
  a=T*i/16
  rows=[[p(j*1.073/33,a+T*(k/8-.5)/16,0) for k in range(9)] for j in range(34)]
  join(VI if i%2==0 else E,rows,False,False)
  line(G,[p(j*1.053/30,a-P/8,.004) for j in range(31)],.015,7)
  for d in sides:
   line(GT,[p(.103+j*.032,a+d*.137*sin(pi*j/19)**.79,.008) for j in range(20)],.008,6)
  x,y,z=p(.369,a,.014)
  ellipse(LA,x,y,z,.051,.016,.099,a+P,14,9)
  x,y,z=p(.217,a,.011)
  pearl(G,x,y,z,.023,n=8)
 cyl(B,0,0,.44,.681,.024,n=68)
 lathe(G,0,0,[(.187,1.358),(.218,1.39),(.141,1.434),(.114,1.491),(.155,1.509),(.158,1.554),(.117,1.56)],42)
 cyl(ON,0,0,1.552,.088,.011,n=24)
def finial(m):
 lathe(G,0,0,[(.065,-.093),(.067,0),(.114,.009),(.117,.059),(.073,.072),(.053,.31),(.026,.38),(.009,.451)],36)
 for r,h,c in [(.104,.131,m),(.069,.266,G),(.042,.337,m)]:
  pearl(c,0,0,h,r,n=24);wire(G,0,0,h,r,.008,28)
for d in sides:
 a=P*d;key='tower'+str(d)
 group(key,'case',(4.61*d,0,0))
 for m,w,h,z,t,r,b in [(K,2.106,5.944,.824,.129,.136,.024),(G,2.11,5.94,.938,.049,.14,.01),(W,2.036,5.858,.974,.232,.102,.028),(B,2.082,5.924,1.169,.109,.132,.019),(G,2.101,5.947,1.237,.035,.151,.008),(RD,2.01,5.831,1.269,2.833,.126,.013),(B,2.067,5.92,4.069,.141,.127,.021),(G,2.095,5.95,4.151,.056,.148,.014),(W,2.064,5.884,4.206,.199,.118,.028),(D,2.116,5.963,4.361,.136,.166,.016),(G,2.119,5.964,4.439,.034,.181,.01),(MA,2.063,5.863,4.485,.112,.149,.028)]:
  # A recessed end for the side instrument and a return channel beneath each cornice.
  if m==RD:
   plate(m,-d*.17,0,z,w-.34,h,t,r,b)
   for u in sides:plate(m,d*.815,u*2.743,z,.367,.332,t,.041,.008)
  else:plate(m,0,0,z,w,h,t,r,b)
 contour(G,0,0,4.596,1.959,5.778,.168,.016)
 plate(RD,0,0,4.574,1.858,5.642,.029,.127)
 for i in sides:
  # structural corner shafts
  for j in sides:post(i*.891,j*2.813,1.271,.144,2.804,MA,1)
  for x in [-.87,.87]:
   ivy(x,.926*i,4.607,.68,1 if x<0 else -1,-i,G,SA,0)
 group('socket'+str(d),key,(0,0,4.613))
 cyl(ON,0,0,-.023,.756,.036,.004,84)
 ring(G,0,0,.012,.853,.111,.062,.015,96)
 ring(D,0,0,.056,.831,.069,.024,.005)
 for k in range(8):
  x,y=polar(.795,k,8)
  stud(x,y,.079,.028)
 for k in range(3):
  wire(B,0,0,.014,.281+.18*k,.009,68)
 for k in range(4):
  x,y=polar(.494,k+.5,4)
  screw(x,y,.021,.052)
 rum(0 if d==-1 else 1,0,0,.026,.18,G)
 for t in [-1,1]:
  shape(I,[(t*.86,-.112),(t*.746,0),(t*.86,.112)],.077,.016,.003)
 diamond(I,0,.833,.079,.068,.093,.016)
 at(key)
 for r in [.891]:wire(G,0,0,4.613,r,.014,68)
 for i in sides:
  pos=(0,i*1.909,4.606)
  if d==-1 and i==-1:
   group('dome',key,pos)
   dome()
  else:repeat('dome'+str(d)+'_'+str(i),'dome',key,pos)
  if i<0:
   group('fin'+str(d),key,(0,-1.909,6.17));finial(MI if d<0 else MD)
  else:
   group('spire'+str(d),key,(0,1.909,6.17));finial(SA)
 face('inner'+str(d),key,-a,1.006,2.681)
 plate(MA,0,0,-.022,5.326,2.66,.034,.086)
 rim(B,0,0,.008,5.305,2.648,.044,.113,.055)
 for u in sides:
  filigree(0,u*1.065,.015,4.823,11,.157,G,MD,1)
 face('end'+str(d),key,a,.679,2.665)
 for i in [0,1]:
  face(('wind' if i==0 else 'bay')+str(d),key,i*pi,2.916,2.665)
  filigree(0,-1.597,.017,1.721,6,.076,GT,SA,0)
  filigree(0,1.619,.031,1.738,7,.069,G,MI,0)
 for j in sides:
  face('tband'+str(d)+'_'+str(j),key,P*j,1.032,2.665)
  filigree(0,1.62,.001,5.556,19,.074,GT,MI,0)
  filigree(0,-1.597,-.011,5.52,19,.075,GT,CA,0)

