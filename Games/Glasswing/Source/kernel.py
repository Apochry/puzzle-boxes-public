# A continuous cylindrical track. Islands, bridges and the stop blocks are solid.
maze=json.loads(open('maze.json',encoding='utf-8-sig').read())
group('shell','chassis',(0,0,-.906))
ring(K,0,0,1.051,1.159,.078,2.59,.012,144)
for z in [1.03,3.589]:
 ring(D,0,0,z,1.26,.18,.135,.014,128)
 wire(G,0,0,z+.03,1.261,.016,136)
 wire(B,0,0,z+.119,1.258,.015,136)
 for j in range(48):
  a=j*T/48
  ellipse(G,*radial(0,-1.262,a),z+.073,.034,.012,.029,a,10,6)
cyl(W,0,0,3.681,1.222,.07,.017,112)
cyl(E,0,0,3.734,1.148,.028,.012,104)
wire(G,0,0,3.755,1.126,.016,122)
for s in [1,-1]:
 for j in range(3):
  path=curve((.177*s,.899),(.742*s,1.071-.132*j),(1.293*s,-.283+.18*j),(.446*s,-.858+.133*j))
  foliage([F,B,J][j],path,3.76,.046,.014,G)
 # Golden pull bow recessed under the cap
 box(D,.36*s,0,3.748,.183,.217,.033,.009,.057)
line(G,[(-.383,0,3.758),(.383,0,3.758)],.021,10)
def route(i,j):return [i,j] in maze or [j,i] in maze
for k in range(72):
 i,j=k//12,k%12
 a=j*T/12;z=3.353-i*.38;b=a+T/12
 rt=route(k,k+1 if j!=11 else k-11);dn=route(k,k+12) or k==66
 # Raised lands leave a continuous trench at the correct depth
 def block(amin,amax,h,ht,m):
  arc(B,1.233,.077,h,ht,pi-amax,pi-amin,.009,7)
  arc(m,1.244,.02,h+.018,ht-.036,pi-amax+.016,pi-amin-.016,.006,6)
 block(a+.073,b-.073,z-.186,.111,E)
 block(a+.073,b-.073,z+.075,.111,N)
 if not rt:block(a+.076,b-.076,z-.074,.148,E)
 if not dn and i<5:block(a-.076,a+.076,z-.299,.218,N)
 if i==5 and k!=66:block(a-.074,a+.074,z-.186,.106,N)
 if not i:block(a-.074,a+.074,z+.074,.112,N)
 # hairline inlay at the bottom of each chased groove
 if rt:arc(I,1.164,.009,z-.009,.018,pi-b,pi-a,.003,12)
 if dn:
  line(I,[(*radial(0,-1.162,a),z),(*radial(0,-1.162,a),z-(.38 if i<5 else .259))],.009,6)
 x,y=radial(0,-1.166,a)
 pearl(U if k in [0,66] else G,x,y,z,.027,.026,10)
 if k==66:
  for s in [-1,1]:
   line(U,[(.061*s,1.199,1.379),(0,1.199,1.31)],.021,7)
 if not rt:
  x,y=radial(0,-1.245,a+pi/12)
  ellipse(B,x,y,z,.056,.014,.05,a+pi/12,10,8)
  ellipse(G,x,y,z,.034,.019,.031,a+pi/12,10,8)
# The guide sockets belong to the plinth and cannot rotate with the cylinder.
at('chassis')
for s in [-1,1]:
 box(D,.283*s,-1.359,.056,.087,.183,.143,.016,.034)
 box(B,.283*s,-1.36,.105,.098,.18,.028,.008,.031)
# Guide rail drops outward about a hinge to free the sleeve
group('guide','chassis',(0,-1.359,.19))
group('axle','guide',(0,0,0),(0,P,0))
cyl(B,0,0,-.308,.094,.616,.022,36)
for s in [1,-1]:wire(G,0,0,s*.246,.092,.017,30)
at('guide')
for s in [1,-1]:
 cyl(B,.163*s,0,0,.026,2.542,.007,16)
 cyl(G,.163*s,0,2.365,.042,.223,.009,20)
 pearl(I,s*.163,0,2.591,.047,.05,14)
box(G,0,0,2.479,.37,.084,.094,.016,.04)
face('runner','guide',0,0,3.353-1.096)
box(B,0,0,-.04,.424,.117,.092,.016,.05)
cyl(K,0,0,-.18,.049,.21,.014,28)
gem(0,0,0,.141,R,.78,n=28)
wire(G,0,0,.036,.141,.018,36)

