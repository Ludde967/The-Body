# Kjør med Blenders Python (pip install bpy): python blodarer_hent_fra_blender.py <Startup.blend> <dump.pkl>
# Leser alle blodårene fra Z-Anatomy («5: Cardiovascular system») med rørtykkelsen brukt, pluss hjertet, nyrene og skjelettet
# som bakgrunn, og skriver dem til en pickle. Deretter: blodarer_pakk.py.
import bpy, sys, re, pickle, numpy as np
BLEND, OUT = sys.argv[-2], sys.argv[-1]
bpy.ops.wm.open_mainfile(filepath=BLEND, use_scripts=False)
for c in bpy.data.collections: c.hide_viewport = False
def un(lc):
    lc.exclude = False; lc.hide_viewport = False
    for c in lc.children: un(c)
for vl in bpy.context.scene.view_layers: un(vl.layer_collection)
for ob in bpy.data.objects: ob.hide_viewport = False
dg = bpy.context.evaluated_depsgraph_get()
def grab(ob):
    e = ob.evaluated_get(dg); me = e.to_mesh()
    if me is None: return None
    me.calc_loop_triangles(); mw = np.array(ob.matrix_world)
    co = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    co = (np.c_[co, np.ones(len(co))] @ mw.T)[:, :3]
    v = np.c_[co[:, 0], co[:, 2], -co[:, 1]].astype(np.float32)   # Z opp -> Y opp
    nt = len(me.loop_triangles); tri = np.empty(nt*3, np.int32); me.loop_triangles.foreach_get('vertices', tri)
    e.to_mesh_clear(); tri = tri.reshape(-1, 3)
    if np.linalg.det(mw[:3, :3]) < 0: tri = tri[:, ::-1].copy()   # speilede objekter: snu trekantene så normalene peker ut
    return (v, tri) if nt else None
D = {}
skipV = re.compile(r'\.[jgi]$|leaflet|papillary', re.I)
for ob in bpy.data.collections['5: Cardiovascular system'].all_objects:
    if ob.type in ('MESH', 'CURVE') and not skipV.search(ob.name):
        g = grab(ob)
        if g: D[ob.name] = g
        else: print('TOM', ob.name)
for n in ['Kidney.l', 'Kidney.r']:
    ob = bpy.data.objects.get(n)
    if ob: D[n] = grab(ob)
    else: print('MANGLER', n)
skip = re.compile(r'Sinus|foramen|canal|\.j$|\.g$|\.i$|cartilage', re.I)
for ob in bpy.data.collections['1: Skeletal system'].all_objects:
    if ob.type == 'MESH' and len(ob.data.polygons) and not skip.search(ob.name): D['BONE:' + ob.name] = grab(ob)
pickle.dump(D, open(OUT, 'wb'))
print('objekter', len(D), 'trekanter i årene', sum(len(x[1]) for k, x in D.items() if not k.startswith('BONE:')))
