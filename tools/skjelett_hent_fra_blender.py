# Kjør med Blenders Python (pip install bpy): python skjelett_hent_fra_blender.py <Startup.blend> <dump.pkl>
# Henter alle beina, tennene, brusken, mellomvirvelskivene og øret fra Z-Anatomy. Bare venstre side og midtlinjen; høyre side speiles i nettleseren.
import bpy, sys, re, pickle, numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[-2])
for c in bpy.data.collections: c.hide_viewport = False
def un(l):
    l.exclude = False; l.hide_viewport = False
    for c in l.children: un(c)
for vl in bpy.context.scene.view_layers: un(vl.layer_collection)
for o in bpy.data.objects: o.hide_viewport = False
dg = bpy.context.evaluated_depsgraph_get()
def grab(ob):
    me = ob.evaluated_get(dg).to_mesh(); me.calc_loop_triangles(); mw = np.array(ob.matrix_world)
    co = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', co); co = np.c_[co.reshape(-1, 3), np.ones(len(co)//3)] @ mw.T
    t = np.empty(len(me.loop_triangles)*3, np.int32); me.loop_triangles.foreach_get('vertices', t); t = t.reshape(-1, 3)
    return np.c_[co[:,0], co[:,2], -co[:,1]], (t[:, ::-1].copy() if np.linalg.det(mw[:3,:3]) < 0 else t)
JA = re.compile(r'^(Intervertebral disc .*|Pubic symphysis|Tympanic membrane\.l|Cochlea\.l|Vestibule\.l)$')
NEI = re.compile(r'Sinus|foramen|canal|\.[jgir]$|nasal septal|alar cartilage', re.I)
D = {}
for o in bpy.data.objects:
    if o.type != 'MESH' or not len(o.data.polygons): continue
    skj = any(c.name == '1: Skeletal system' for c in o.users_collection)
    if (skj and not NEI.search(o.name)) or JA.match(o.name) or o.name == 'Parietal bone.r': D[o.name] = grab(o)
pickle.dump(D, open(sys.argv[-1], 'wb')); print('objekter', len(D), 'trekanter', sum(len(f) for _, f in D.values()))
