# Three interleaved lanterns. Corner marks give a redundant code for colour.
group('lightbox','end1',(0,0,.106))
for k,(x,y,step,r) in enumerate([(.018,-.026,.448,1.082),(1.874,.087,.284,.682)]):
 group(['lampwork','pattern'][k],'lightbox',(x,y,.043))
 medallion(0,0,0,r,AB)
 for t in [.881,.917,1.02]:wire(GT,0,0,.079,r*t,.01,82)
 ticks(B,0,0,.071,r*.919,72,.011,.051,.016,3)
 plate(D,0,0,.072,step*3.16,step*3.16,.063,.203)
 rim(G,0,0,.117,step*3.133,step*3.133,.042,.183,.024)
 for j in range(9):
  a,b=step*(j%3-1),step*(1-j//3)
  key=('light' if not k else 'sample')+str(j)
  group(key,['lampwork','pattern'][k],(a,b,.136))
  plate(ON,0,0,0,step*.928,step*.928,.031,step*.218)
  plate('slate',0,0,.021,step*.861,step*.861,.019,step*.213)
  contour(G,0,0,.039,step*.915,step*.915,step*.224,.007,5)
  for i in range(3):
   group(key+'bit'+str(i),key,((i-1)*step*.233,0,.041))
   cyl(I,0,0,0,.063*step,.011,.003,14)
 at(['lampwork','pattern'][k])
 for d in sides:
  for j in sides:
   x,y=step*1.31*d,step*1.308*j
   stud(x,y,.15,.044)
at('lightbox')
for u in sides:
 at('lightbox')
 x=1.862+.217*u;diamond(GT,x,-.84,.029,.193,.159)
 group('panel'+str((u+1)//2),'lightbox',(x,-.84,.062))
 gem(0,0,0,.089,MD if u<0 else VI,n=25)
at('lightbox')
dash(G,1.198,-1.104,2.506,-1.104,.028,.021)
for j in range(3):
 y=.793*(1-j);x=-2.036
 at('lightbox')
 cyl(D,x,y,.004,.383,.051,.013,52)
 wire(G,x,y,.053,.358,.019,56)
 group('mask'+str(j),'lightbox',(x,y,.139))
 m=[PF,'mint',BL][j]
 cyl(ON,0,0,-.068,.309,.136,.018,58)
 for d in sides:
  wire(m,0,0,.057*d,.283,.022,49)
  for k in range(9):
   a,b=(k%3-1)*.134,(1-k//3)*.134
   c=[ '110001100','100011001','110101001'][j][k]=='1'
   plate(m if c else 'slate',a,b,.081*d-.011,.112,.112,.022,.035,.005,4)
   if c:pearl(I,a,b,.094*d,.018,.009,10)
 for h in [-.04,0,.04]:wire(G,0,0,h,.305,.007,48)
 group('flip'+str(j),'lightbox',(-1.438,y,.067))
 medallion(0,0,0,.176,MA)
 dash(G,0,-.096,0,.096,.084,.009)
 for d in sides:
  shape(I,[(d*.027,.082),(d*.127,0),(d*.027,-.082)],.081,.011)
 counted(0,-.247,.019,j+1,.021,m,.069)

