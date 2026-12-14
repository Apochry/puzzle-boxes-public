# White hart passant. Model the skeleton in the local frame of the turntable.
white='shell'
def weld(m,voxel,rounds):
 import bmesh
 vs,fs=buf[(part,m)]
 mesh=bpy.data.meshes.new('casting')
 mesh.from_pydata(vs,[],fs);mesh.update()
 ob=bpy.data.objects.new('armature mould',mesh);bpy.context.collection.objects.link(ob)
 bpy.context.view_layer.objects.active=ob;ob.select_set(True)
 mesh.remesh_voxel_size=voxel
 bpy.ops.object.voxel_remesh()
 mesh=ob.data;bm=bmesh.new();bm.from_mesh(mesh)
 for _ in range(rounds):bmesh.ops.smooth_vert(bm,verts=list(bm.verts),factor=.74,use_axis_x=True,use_axis_y=True,use_axis_z=True)
 bm.to_mesh(mesh);bm.free()
 buf[(part,m)]=([tuple(v.co) for v in mesh.vertices],[tuple(p.vertices) for p in mesh.polygons])
 bpy.data.objects.remove(ob,do_unlink=True)
 bpy.data.meshes.remove(mesh)
def spindle(m,path,n=28):
 # close a swelling volume in sections perpendicular to the X axis
 rows=[]
 for x,y,z,w,h in smoothpath(path):
  rows.append([(x,y+w*cos(t),z+h*sin(t)) for t in [i*T/n for i in range(n)]])
 if path[-1][0]<path[0][0]:rows.reverse()
 join(m,rows)
def bellcurve(m,path,n=28):
 rows=[]
 for x,y,z,w,h in smoothpath(path):
  rows.append([(x+h*cos(t),y+w*sin(t),z) for t in [i*T/n for i in range(n)]])
 if path[-1][2]<path[0][2]:rows.reverse()
 join(m,rows)
spindle(white,[(-1.212,0,2.044,.036,.078),(-1.085,0,2.077,.311,.461),(-.81,0,2.091,.495,.645),(-.551,0,2.066,.513,.683),(-.169,0,2.008,.488,.643),(.276,0,1.986,.448,.561),(.744,0,2.072,.36,.433),(1.19,0,2.079,.428,.531),(1.489,0,2.118,.343,.435),(1.664,0,2.144,.164,.266),(1.713,0,2.127,.011,.063)],44)
bellcurve(white,[(-.759,0,1.537,.186,.173),(-.796,0,1.786,.39,.371),(-.832,0,2.16,.468,.555),(-.9,0,2.443,.444,.608),(-1.064,0,2.741,.375,.47),(-1.187,0,3.075,.311,.355),(-1.208,0,3.39,.264,.292),(-1.229,0,3.571,.214,.237),(-1.241,0,3.719,.105,.107)])
# The near knee is flexed. Far foot and the two hind feet carry the weight.
feet=[]
for d in [-1,1]:
 v=d*.295
 bellcurve(white,[(-.56,v*.86,2.68,.069,.095),(-.703,v,2.357,.176,.234),(-.859,v*1.11,2.088,.206,.285),(-.72,v*1.11,1.811,.186,.239),(-.583,v*1.13,1.551,.134,.169)])
 if d<0:
  sweep(white,[(-.817,v*1.133,1.96,.122,.181),(-.74,v*1.178,1.749,.165,.216),(-.814,v*1.191,1.57,.145,.167),(-1.123,v*1.211,1.483,.103,.112),(-1.49,v*1.23,1.414,.087,.103),(-1.561,v*1.23,1.345,.092,.094),(-1.501,v*1.23,1.244,.077,.082),(-1.198,v*1.213,.969,.058,.061),(-1.071,v*1.208,.866,.082,.076),(-1.052,v*1.208,.724,.069,.081)],26)
  feet.append((-1.054,v*1.208,.754,-.914))
 else:
  bellcurve(white,[(-.706,v,1.918,.164,.222),(-.606,v*1.082,1.59,.157,.169),(-.61,v*1.05,1.328,.121,.128),(-.67,v*1.126,.975,.082,.095),(-.679,v*1.126,.917,.084,.108),(-.68,v*1.12,.817,.068,.072),(-.657,v*1.107,.357,.054,.051),(-.667,v*1.09,.244,.075,.081),(-.708,v*1.089,.138,.067,.073),(-.745,v*1.089,.087,.063,.067)])
  feet.append((-.741,v*1.089,.126,0))
 c=.241*d;h=1.471+c;u=1.291+1.895*c
 bellcurve(white,[(1.171,v*.765,2.549,.093,.121),(1.26,v,2.308,.201,.286),(1.278,v*1.08,2.048,.238,.37),(1.149,v*1.116,1.721,.211,.391),(1.055+c*.59,v*1.11,1.486,.154,.211),(1.135+c*.713,v*1.115,1.379,.14,.209)])
 sweep(white,[(1.041+c*.4,v*1.079,1.723,.152,.24),(1.08+c*.662,v*1.125,1.483,.16,.219),(1.283+c*.876,v*1.163,1.26,.128,.154),(h,v*1.18,1.066,.086,.109),(h+.024,v*1.183,1.004,.095,.093),(h-.016,v*1.176,.894,.073,.071),(u+.125,v*1.173,.366,.054,.062),(u+.098,v*1.17,.232,.074,.083),(u,v*1.17,.108,.062,.068)],26)
 feet.append((u,v*1.17,.126,0))
# Sculpt the haunch, tail and crest together.
sweep(white,[(1.339,0,2.438,.123,.115),(1.571,0,2.438,.146,.128),(1.722,0,2.321,.132,.109),(1.786,.019,2.161,.083,.073),(1.827,.04,2.074,.014,.006)])
weld(white,.022,11)
for i,(x,y,z,r) in enumerate(feet):
 group('hoof'+str(i),'hart',(x,y,z),(0,r,0))
 for d in [-1,1]:
  spindle('bronze',[(.076,d*.041,-.037,.017,.04),(.023,d*.043,-.041,.052,.081),(-.072,d*.045,-.057,.049,.068),(-.156,d*.046,-.086,.028,.039),(-.182,d*.046,-.108,.003,.009)])
  line(G,[(-.163,d*.046,-.057),(-.069,d*.089,-.021),(.021,d*.089,-.013)],.007)
 lathe(B,0,0,[(.094,-.013),(.1,.004),(.083,.067),(.077,.086)],28)
 for q in [0,.057]:wire(G,0,0,q,.095-q*.182,.011,28)
 for j in range(9):
  a,b=polar(.091,j,9);pearl('garnet',a,b,.031,.014,.022,10)
at('hart')
from mathutils.bvhtree import BVHTree
def hull(m):
 v,f=buf[part,m]
 return BVHTree.FromPolygons(v,f)
bodyHull=hull(white)
def skin(x,z,d,r=.004,h=bodyHull):
 p=h.ray_cast((x,1.2*d,z),(0,-d,0),2.4)[0]
 return (x,(p.y if p else 0)+d*r,z)
# Chased foliate pattern in the porcelain glaze, flush with the cast surface.
for d in [-1,1]:
 def etch(path,m=G,r=.012):
  pts=smoothpath(path,7)
  horn(m,[(*skin(x,z,d,.003),.001+r*sin(pi*j/(len(pts)-1))**.57) for j,(x,z) in enumerate(pts)],9)
 etch([(-.854,2.339),(-.668,2.143),(-.221,1.956),(.224,1.942),(.731,2.056),(1.203,2.252),(1.421,2.224),(1.468,2.067),(1.352,1.963),(1.223,2.014),(1.244,2.121),(1.328,2.125)],G,.022)
 etch([(-.70,2.115),(-.285,1.881),(.172,1.852),(.633,1.957),(.982,2.109),(1.177,2.247)])
 etch([(-.319,1.896),(-.572,1.873),(-.829,2.02),(-.816,2.193),(-.683,2.205),(-.629,2.117),(-.692,2.06)],B,.018)
 for j in range(8):
  x=-.374+j*.18;z=1.872+.194*(x-.081)**2
  pearl(G,*skin(x,z,d,.006),.024,.032,12)
  if j in [1,3,5]:
   etch([(x,z),(x-.049,z-.082),(x,z-.196),(x+.048,z-.082),(x,z)])
   pearl('garnet',*skin(x,z-.09,d,.009),.032,.063,20)
 for j in range(6):
  x=-.375+.238*j;z=1.975+.291*(x-.078)**2
  etch([(x,z),(x+.037,z+.091),(x+.144,z+.145)],G,.041)
  pearl(G,*skin(x+.142,z+.204,d),.024,.024,16)
 # tiny brass rosettes inset in each shoulder
 for x,z in [(-.691,2.106),(1.312,2.065)]:
  p=skin(x,z,d)
  pearl(B,*p,.092,.094,28);pearl(G,x,p[1]+d*.039,z,.077,.082,24)
  pearl(E,x,p[1]+d*.063,z,.063,.064,24)
  pearl('ice',x,p[1]+d*.117,z,.028,.034,20)
 # carved falling locks along chest
 for j in range(4):
  y=(.032+j*.095)*d
  for k in range(3):
   x=-1.492+.025*j*j+.068*k*k
   z=2.954-k*.262-.058*j
   path=[(x+.147,y*.56,z+.11,.067,.055),(x+.019,y,z-.091,.113,.097),(x-.039,y*1.116,z-.267,.089,.077),(x-.011,y*1.241,z-.389,.036,.046),(x-.042,y*1.311,z-.452,.002,.002)]
   sweep('shell' if (j+k)%3 else 'snow',path,18)
   horn(G,[(a-b*.921,f+.004*d,c,.011*b/.099+.001) for a,f,c,r,b in path],8)
# Tapered torc following the throat.
def torc(z,amount=0):
 f=(z-2.752)/.33
 return (-1.063-.124*f,.48-.115*f+amount,.379-.064*f+amount)
for material,z1,z2,amp in [(D,2.803,3.016,.022),(E,2.818,3.001,.031),(G,2.798,2.834,.04),(G,2.991,3.027,.04)]:
 rows=[]
 for z in [z1,(z1+z2)*.5,z2]:
  x,a,b=torc(z,amp);rows.append([(x+a*cos(t),b*sin(t),z+.085*cos(t)) for t in np.arange(72)*T/72])
 join(material,rows)
x,a,b=torc(2.911,.036)
for j in range(32):
 t=j*T/32
 pearl(G if j%4 else R,x+a*cos(t),b*sin(t),2.911+.085*cos(t),.024 if j%4 else .047,.026 if j%4 else .069,16)
# Pectoral of chrysocolla, surrounded by a sunburst
group('torc','hart',(-1.58,-.105,2.635),(0,-1.401,.438))
cyl(G,0,0,-.066,.193,.128,.021)
cyl('garnet',0,0,.038,.178,.042,.011)
wire(G,0,0,.081,.153,.019)
for j in range(16):
 x,y=polar(.164,j,16);pearl(G,x,y,.077,.023,.027)
pearl('sea',0,0,.092,.121,.083,32)
pearl('ice',0,0,.153,.073,.033,24)
group('head','hart',(-1.267,0,3.506),(0,-.056,.561))
spindle(white,[(.281,0,.048,.041,.071),(.19,0,.043,.211,.278),(.049,0,.036,.272,.329),(-.146,0,.042,.277,.321),(-.301,0,.009,.233,.251),(-.455,0,-.036,.169,.168),(-.659,0,-.112,.136,.127),(-.81,0,-.132,.135,.121),(-.884,0,-.129,.09,.089)],42)
spindle(white,[(.129,0,-.022,.156,.149),(-.059,0,-.103,.246,.207),(-.224,0,-.142,.216,.174),(-.474,0,-.205,.133,.101),(-.708,0,-.261,.114,.064),(-.808,0,-.264,.076,.038)])
weld(white,.0115,6)
face=hull(white)
spindle('black',[(-.817,0,-.107,.103,.067),(-.856,0,-.11,.144,.084),(-.92,0,-.128,.112,.083),(-.953,0,-.143,.066,.045)],30)
for d in [-1,1]:
 def facepath(m,path,r=.009,depth=.004):
  pts=smoothpath(path)
  horn(m,[(*skin(x,z,d,depth,face),.001+r*sin(pi*j/(len(pts)-1))**.64) for j,(x,z) in enumerate(pts)],10)
 facepath('bronze',[(-.838,-.218),(-.745,-.223),(-.618,-.211),(-.532,-.181)],.009)
 facepath('bone',[(-.782,-.246),(-.688,-.248),(-.551,-.201)],.013)
 horn(K,[(-.938,.073*d,-.132,.004),(-.902,.124*d,-.103,.022),(-.871,.143*d,-.124,.008)])
 # sculpted almond socket and eyelids
 ex,ey,ez=skin(-.276,.079,d,-.042,face)
 pearl('bronze',ex,ey,ez,.099,.086,28)
 pearl('black',ex-.014,ey+.022*d,ez,.079,.07,28)
 pearl('lamp',ex-.052,ey+.089*d,ez+.033,.014,.015,14)
 pearl('ivory',ex-.021,ey+.095*d,ez+.019,.006,.006,10)
 facepath('black',[(-.407,.024),(-.314,.139),(-.212,.156),(-.137,.184)],.025,.022)
 facepath(G,[(-.417,.053),(-.332,.163),(-.219,.198),(-.107,.239)],.023)
 facepath(B,[(-.402,.025),(-.267,-.004),(-.191,.024),(-.156,.091)],.011,.017)
 facepath(G,[(-.142,.008),(-.26,-.071),(-.387,-.058),(-.578,-.082)],.012)
 for j in range(3):pearl(G,*skin(-.276+j*.065,-.134+j*.022,d,.003,face),.013,.018,12)
 # Flared leaf ears with recessed enamel centres, a gilded rim and ivory fold
 a=Vector((.061,d*.171,.114))
 vec=Vector((.448 if d<0 else .156,d*.547,.401 if d<0 else .516));w=Vector((-.56,-d*.196,.837)).normalized()
 normal=Vector((-.55,.79*d,-.057)).normalized()
 def ear(t,r,h):
  width=.173*max(0,sin(t*pi))**.822
  return tuple(a+vec*t+w*r*width+normal*(h*width+.023*sin(pi*t)))
 rows=[[ear(t,cos(u),.343*sin(u)) for u in np.arange(28)*T/28] for t in np.linspace(.001,.999,25)]
 join(white,rows)
 for k,col in enumerate(['foil','biscuit','garnet']):
  rows=[[ear(t,cos(u)*(.831-k*.213),(.399+.07*k)+.049*sin(u)) for u in np.arange(14)*T/14] for t in np.linspace(.075,.967,24)]
  join(col,rows)
 horn('shell',[(*ear(t,-.572+.118*t,.611),.002+.017*sin((t-.122)*1.35*pi)) for t in np.linspace(.129,.85,9)])

 # Engraved gilt antlers. One swept beam per side with a brow tine, bay, trey and crown.
 def tine(path,k=18):
  coords=[(x,d*y,.269+.864*(z-.269),r) for x,y,z,r in path]
  horn(G,coords,k)
  if k>14:
   for j in [-1,1]:horn(B,[(x+j*r*.56,y-d*r*.773,z,max(.001,r*.061)) for x,y,z,r in coords],6)
 q=-d*.154
 tine([(-.038,.151,.254,.093),(-.047,.201,.434,.086),(-.063,.369,.682,.081),(.079,.592,.964,.076),(.393+q,.795,1.18,.064),(.814+q,.963,1.344,.059),(1.116+q,1.087,1.562,.051),(1.294+q,1.132,1.826,.037),(1.348+q,1.085,2.129-.096*d,.003)],26)
 for j in range(3):wire(B if j==1 else G,-.047,d*(.154+.019*j),.33+.037*j,.106-j*.005,.018,28)
 for j in range(11):
  x,y=polar(.111,j,11);pearl(G,x-.044,y+d*.181,.386,.023,.037,10)
 tine([(-.052,.238,.459,.061),(-.226,.326,.588,.052),(-.532,.394,.787,.036),(-.607,.391,1.042,.002)])
 tine([(-.033,.445,.76,.062),(-.149,.558,.974,.049),(-.276,.673,1.247,.033),(-.248,.716,1.542+.052*d,.002)])
 tine([(.339+q*.82,.769,1.152,.057),(.28+q*.74,.906,1.407,.042),(.259+q*.711,.935,1.729,.029),(.349+q*.793,.862,1.961+.066*d,.002)])
 tine([(.827+q,.967,1.349,.049),(.816+q,1.032,1.594,.04),(.803+q,1.072,1.898,.025),(.925+q,1.049,2.166-.063*d,.003)])
 tine([(1.075+q,1.067,1.525,.046),(1.417+q,1.085,1.561,.035),(1.709+q,1.064,1.71,.024),(1.872+q,.914,1.983,.002)])
 tine([(1.256+q,1.122,1.739,.039),(1.475+q,1.307,1.929,.031),(1.652+q,1.309,2.178+.021*d,.002)],12)
 # Tiny drops in the brow band
 for j in range(5):
  x=-.416+j*.068;z=.121+j*.049
  pearl(G,*skin(x,z,d,.009,face),.013,.019,10)

