import bpy,re
from pathlib import Path
from mathutils import Matrix,Quaternion,Vector
base=Path(PROJECT_ROOT).resolve(strict=True)
source=base/'LadyZhen/Model/LadyZhenBody.fbx'
import hashlib
assert hashlib.sha256(source.read_bytes()).hexdigest().upper()=='FE6F9A9E4C24621BCD3365CDA749013FD44BC9491A47F650A390A740FDB529FB', 'Recheck mesh component mapping before fitting a changed source'
docs=re.findall(r'^--- !u!(\d+) &(\d+)\s*(.*?)(?=^---|\Z)',(base/'Unity/Assets/Sample/Sample.prefab').read_text(),re.M|re.S)
def field(d,k):return re.search(r'm_'+k+r': (.*)',d)[1]
names={i:field(d,'Name') for t,i,d in docs if t=='1'}
def ref(d,k):return re.search(r'fileID: (\d+)',field(d,k))[1]
def vec(d,k):return [float(x.split(':')[1]) for x in field(d,'Local'+k).strip('{}').split(',')]
nodes={}
for t,i,d in docs:
 if t!='4':continue
 x,y,z,w=vec(d,'Rotation')
 nodes[i]=(names[ref(d,'GameObject')],ref(d,'Father'),Matrix.LocRotScale(Vector(vec(d,'Position')),Quaternion((w,x,y,z)),Vector(vec(d,'Scale'))))
C=Matrix(((-1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))
rig={}
def walk(i,parent,m):
 n,_,local=nodes[i]
 m=m@local
 rig[n]=(parent,C@m@Matrix.Diagonal((-1,1,1,1)))
 for j,(_,p,_) in nodes.items():
  if p==i:walk(j,n,m)
walk(next(i for i,v in nodes.items() if v[0]=='root'),None,Matrix.Identity(4))
assert len(rig)==43
def components(mesh):
 adj=[set() for v in mesh.vertices]
 for e in mesh.edges:
  a,b=e.vertices
  adj[a].add(b);adj[b].add(a)
 left=set(range(len(adj)))
 while left:
  q=[left.pop()]
  for a in q:
   for b in adj[a]&left:left.remove(b);q.append(b)
  yield q
out=source.with_name('LadyZhenBody_Rigged.fbx')
if globals().get('OUTPUT'):out=Path(OUTPUT)
assert not out.exists(),str(out)
def ramp(x,a,b):return min(1,max(0,(x-a)/(b-a)))
def fit(o):
 mesh=o.data
 assert len(mesh.vertices)==1178 and not o.vertex_groups
 groups={n:o.vertex_groups.new(name=n) for n in rig}
 parts=list(components(mesh))
 assert [len(q) for q in parts]==[20,352,36,18,50,112,40,18,36,18,50,112,40,18,80,18,24,24,24,40,24,24]
 for k,q in enumerate(parts):
  for j in q:
   v=mesh.vertices[j]
   X,y,z=o.matrix_world@v.co
   x=abs(X)
   s=1 if X>0 else -1
   side='_l' if s>0 else '_r'
   u=x*.96
   h=z*.65
   if k in (4,5,6,7,10,11,12,13):
    u=.07+1.46*(x-.073)-.38*max(0,x-.36)
    h=.6335+.75*(z-.98+.84*(min(x,.257)-.073)+.47*max(0,x-.257))
    chain=[(.085,'spine_03'),(.143,'clavicle'+side),(.205,'upperarm'+side),(.312,'upperarm'+side),(.403,'lowerarm'+side),(.469,'lowerarm'+side),(.53,'hand'+side)]
    t=u
   elif h<.333:
    leg=ramp(x,0,.11)*.68
    a=ramp(h,.115,.225)
    weights={'pelvis':1-leg,'thigh'+side:leg*a,'calf'+side:leg*(1-a)}
    chain=None
   else:
    chain=[(.334,'pelvis'),(.433,'spine_01'),(.541,'spine_02'),(.633,'spine_03'),(.718,'neck_01')]
    t=h
   if chain:
    weights={chain[0][1]:1}
    for (lo,b),(hi,c) in zip(chain,chain[1:]):
     if t>=lo:
      f=ramp(t,lo,hi)
      weights={b:1} if b==c else {b:1-f,c:f}
   v.co=(s*u,y*.87,h)
   for n,w in weights.items():
    if w>0:groups[n].add([j],w,'REPLACE')
 o.matrix_world=Matrix.Identity(4)
 mesh.update()
def run():
 bpy.ops.import_scene.fbx(filepath=str(source))
 o,=temp.objects
 fit(o)
 ad=bpy.data.armatures.new('Unit')
 a=bpy.data.objects.new('Armature',ad)
 temp.collection.objects.link(a)
 bpy.context.view_layer.objects.active=a
 a.select_set(True)
 bpy.ops.object.mode_set(mode='EDIT')
 for n,(p,m) in rig.items():
  b=ad.edit_bones.new(n)
  b.tail=(0,.05,0)
  b.matrix=m
  if p:b.parent=ad.edit_bones[p]
 bpy.ops.object.mode_set(mode='OBJECT')
 o.parent=a
 o.modifiers.new('Unit','ARMATURE').object=a
 o.select_set(True)
 # Bake Blender Z-up into both data blocks, leaving identity FBX object transforms.
 axis=Matrix.Rotation(-1.5707963267948966,4,'X')
 ad.transform(axis)
 o.data.transform(axis)
 a.matrix_world=axis.inverted()
 bpy.context.view_layer.update()
 from io_scene_fbx import export_fbx_bin as ex
 original=ex.fbx_connections_elements
 def connect(root,scene):
  ids={node.bdata:node.fbx_uuid for node in scene.objects if not node.is_bone}
  aid,mid=ids[a],ids[o]
  elem_empty,elem_connection=ex.elem_empty,ex.elem_connection
  links=elem_empty(root,b'Connections')
  for link in scene.connections:
   if link[1]==mid and link[2]==0:
    link=(*link[:2],aid,*link[3:])
   elem_connection(links,*link)
 try:
  ex.fbx_connections_elements=connect
  bpy.ops.export_scene.fbx(filepath=str(out),use_selection=True,add_leaf_bones=False,bake_anim=False,path_mode='RELATIVE',use_armature_deform_only=False,apply_scale_options='FBX_SCALE_UNITS')
 finally:
  ex.fbx_connections_elements=original
 before=set(temp.objects)
 bpy.ops.import_scene.fbx(filepath=str(out))
 new=set(temp.objects)-before
 arm,=[v for v in new if v.type=='ARMATURE']
 body,=[v for v in new if v.type=='MESH']
 assert len(arm.data.bones)==len(rig)
 for b in arm.data.bones:
  p,m=rig[b.name]
  assert (b.parent.name if b.parent else None)==p
  actual=arm.matrix_world@b.matrix_local
  assert (actual.translation-m.translation).length<.0001,b.name
  assert abs(actual.to_quaternion().dot(m.to_quaternion()))>.99999,b.name
 assert len(body.data.vertices)==1178 and body.find_armature()==arm
 assert len(body.data.uv_layers)==len(o.data.uv_layers)>0
 assert all(abs(sum(g.weight for g in v.groups)-1)<.0001 and len(v.groups)<=4 for v in body.data.vertices)
 def points():
  obj=body.evaluated_get(bpy.context.evaluated_depsgraph_get())
  return [obj.matrix_world@v.co for v in obj.data.vertices]
 rest=points()
 for n in ['lowerarm_l','lowerarm_r','thigh_l','thigh_r','spine_02']:
  b=arm.pose.bones[n]
  b.rotation_quaternion=Quaternion((0,0,1),.4)
  delta=max((v-w).length for v,w in zip(rest,points()))
  print(n,delta)
  assert delta>.005
  b.matrix_basis=Matrix.Identity(4)
 print('Verified',out)
old=bpy.context.window.scene
temp=bpy.data.scenes.new('RigCheck')
try:
 bpy.context.window.scene=temp
 run()
finally:
 if bpy.context.mode=='EDIT_ARMATURE':bpy.ops.object.mode_set(mode='OBJECT')
 bpy.context.window.scene=old
 for obj in list(temp.objects):bpy.data.objects.remove(obj,do_unlink=True)
 bpy.data.scenes.remove(temp)
