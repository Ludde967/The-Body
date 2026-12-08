# Kjør med Blenders Python (pip install bpy): python organer_hent_fra_blender.py <Startup.blend> <dump.pkl>
# Leser organene fra Z-Anatomy med alle modifikatorer brukt (glatting, tykkelse, kurver som rør) og skriver dem til en pickle.
# Deretter: organer_kvinne.py (endetarmen og de kvinnelige kjønnsorganene), så organer_pakk.py.
# Objektene i Z-Anatomy som brukes til endetarmen og tykktarmen (Sigmoid colon, Descending colon) hentes alltid med.
import bpy, sys, os, re, pickle, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from organer_definisjoner import O, DECOR
BLEND, OUT = sys.argv[-2], sys.argv[-1]
bpy.ops.wm.open_mainfile(filepath=BLEND)
for c in bpy.data.collections: c.hide_viewport = False
def un(lc):
    lc.exclude = False; lc.hide_viewport = False
    for c in lc.children: un(c)
for vl in bpy.context.scene.view_layers: un(vl.layer_collection)
for ob in bpy.data.objects: ob.hide_viewport = False
dg = bpy.context.evaluated_depsgraph_get()
def grab(ob, sec=()):
    e = ob.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles()
    mw = np.array(ob.matrix_world)
    co = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    co = (np.c_[co, np.ones(len(co))] @ mw.T)[:, :3]
    v = np.c_[co[:, 0], co[:, 2], -co[:, 1]].astype(np.float32)   # Z opp -> Y opp
    nt = len(me.loop_triangles); tri = np.empty(nt*3, np.int32); me.loop_triangles.foreach_get('vertices', tri)
    mi = np.empty(nt, np.int32); me.loop_triangles.foreach_get('material_index', mi)
    mats = [(s.material.name if s.material else '') for s in ob.material_slots]
    flag = np.array([1 if m in sec else 0 for m in mats] + [0], np.uint8)
    tf = flag[np.clip(mi, 0, len(mats))] if mats else np.zeros(nt, np.uint8)
    e.to_mesh_clear()
    tri = tri.reshape(-1, 3)
    if np.linalg.det(mw[:3, :3]) < 0: tri = tri[:, ::-1].copy()   # speilede objekter (venstre side): snu trekantene så normalene peker ut
    return v, tri, tf
D = {}
for org in O:
    names = org['parts'] if isinstance(org['parts'], list) else sum(org['parts'].values(), [])
    for n in names:
        if n.startswith('GEN'): continue   # lages av organer_kvinne.py
        ob = bpy.data.objects.get(n)
        if not ob: print('MISSING', n); continue
        D[n] = grab(ob, org['sec'])
for n in ['Sigmoid colon', 'Descending colon']:
    D[n] = grab(bpy.data.objects[n])
for n, *_ in DECOR:
    ob = bpy.data.objects.get(n)
    if ob: D[n] = grab(ob)
    else: print('MISSING', n)
skip = re.compile(r'Sinus|foramen|canal|\.j$|\.g$|\.i$|cartilage', re.I)
bones = [ob for ob in bpy.data.collections['1: Skeletal system'].all_objects if ob.type == 'MESH' and len(ob.data.polygons) and not skip.search(ob.name)]
for ob in bones: D['BONE:' + ob.name] = grab(ob)
pickle.dump(D, open(OUT, 'wb'))
print('objects', len(D), 'tris', sum(len(x[1]) for k, x in D.items() if not k.startswith('BONE:')), 'bone tris', sum(len(x[1]) for k, x in D.items() if k.startswith('BONE:')))
