# The assay. Arms are calibrated in units of 0.536.
group('scale','end-1',(0,0,.108))
mihrab(0,-.69,0,1.11,1.69,AB,2,G)
for d in sides:
 for i in range(3):
  x=d*(.937+.487*i)
  mihrab(x,-.526,0,.391,1.021-.082*i,RD,2,GT,False)
  ivy(x-.165*d,-.434,.027,.318,d,1,G,SA,0)
  gem(x,.137,.027,.062,MD,.51,n=18)
# Fixed level, index and reference marks
for d in sides:
 plate(AB,2.367*d,.414,.034,.223,1.047,.047,.099)
 for j in range(-4,5):
  dash(I if j==0 else GT,2.263*d,.414+.097*j,2.44*d-(.045*d if j%2 else 0),.414+.097*j,.081,.012 if j else .022)
 plate(G,2.386*d,.416,.095,.154,.048,.026,.021)
bridge(G,0,.414,.049,.472,.97,2.171,.012,42)
for i in range(-6,7):
 dash(I if i==0 else GT,*[v+(0 if idx%2==0 else .414) for idx,v in enumerate([*polar(.32 if i%2==0 else .367,i,64),*polar(.462,i,64)])],.059,.008 if i else .016)
group('beam','scale',(0,.414,.166))
plate(D,0,0,0,4.63,.229,.107,.112,.019)
plate(B,0,0,.096,4.571,.182,.048,.086,.009)
plate(RD,0,0,.132,4.466,.092,.017,.042)
for j in range(-4,5):
 x=j*.536
 counted(x,.014,.148,abs(j),.021,I,.071)
 for d in sides:
  diamond(G,x+d*.21,0,.145,.031,.045)
shape(B,[(-.127,.09),(0,.443),(.127,.09)],0,.073,.013)
diamond(MI,0,.312,.072,.041,.123)
for i,k in enumerate([-4,-2,-1,2,3]):
 group('hook'+str(i),'beam',(k*.536,-.179,.09))
 plate(G,0,.031,-.054,.203,.226,.099,.073,.015)
 cyl(D,0,0,.042,.067,.196,.011,24)
 wire(G,0,0,.214,.073,.012,24)
 cyl(I,0,0,.223,.042,.021,.005,20)
at('scale')
cyl(D,0,.414,.027,.123,.34,.017,32)
medallion(0,.414,.311,.219,LA)
gem(0,.414,.381,.102,SA,n=22)
# velvet bottom rail with individual numbered cradles
plate(B,0,-.898,.023,4.252,.581,.052,.138)
plate(AB,0,-.898,.056,4.17,.532,.038,.121)
for j in range(5):
 x=(j-2)*.772
 plate(ON,x,-.899,.092,.462,.471,.031,.094)
 contour(GT,x,-.899,.126,.482,.485,.113,.008)
 for d in sides:stud(x+d*.32,-.898,.093,.036)
 group('mass'+str(j),'scale',(x,-.914,.302))
 wire(G,0,.158,-.012,.082,.024,34,8)
 plate(B,0,0,-.075,.368,.289,.162,.073,.024)
 plate([LA,MD,'amethyst',VI,SA][j],0,0,.076,.326,.241,.03,.062,.009)
 contour(G,0,0,.102,.326,.246,.06,.009)
 for k in range(j+1):
  u,v=[(0,0),(-1,1),(1,-1),(-1,-1),(1,1)][(k if j%2==0 else k+1)]
  pearl(I,.084*u,.059*v,.111,.03,.013,14)
 at('scale')

