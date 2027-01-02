# Kjør med Blenders Python (pip install bpy): python tillegg_hent_innvoller.py <Startup.blend> <dump.pkl>
# Henter hjertet, lungene, nyrene, kjertlene, årene og strupehodet fra Z-Anatomy, til tillegg_pakk.py (tredje fil).
import bpy, sys, re, pickle, numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[-2], use_scripts=False)
for c in bpy.data.collections: c.hide_viewport = False
def un(l):
    l.exclude = False; l.hide_viewport = False
    for c in l.children: un(c)
for vl in bpy.context.scene.view_layers: un(vl.layer_collection)
for o in bpy.data.objects: o.hide_viewport = False
R = re.compile(r"trache|laryn|thyro|cric|aryt|cornic|epiglot|hyoid bone|vocal|Hypothalamus|Thalamus|Pineal|ypophysis|Diaphragm|ischiocav|bulbosp|perine|levator ani|pubococ|puborec|iliococ|coccygeus|Hip bone|Sacrum|sphincter|cremaster|Sphenoid bone", re.I)
dg = bpy.context.evaluated_depsgraph_get()
def grab(ob):
    e = ob.evaluated_get(dg); me = e.to_mesh()
    if me is None or not len(me.vertices): return
    me.calc_loop_triangles(); mw = np.array(ob.matrix_world); nt = len(me.loop_triangles)
    co = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', co); co = np.c_[co.reshape(-1, 3), np.ones(len(co)//3)] @ mw.T
    t = np.empty(nt*3, np.int32); me.loop_triangles.foreach_get('vertices', t); t = t.reshape(-1, 3)
    if np.linalg.det(mw[:3, :3]) < 0: t = t[:, ::-1].copy()
    e.to_mesh_clear()
    if nt: return np.c_[co[:, 0], co[:, 2], -co[:, 1]], t
D = {}
TOPP = {}
def gaa(c, t):
    for o in c.objects: TOPP.setdefault(o.name, set()).add(t)
    for k in c.children: gaa(k, t)
for c in bpy.data.collections:
    if re.match(r"[58]: ", c.name): gaa(c, c.name[0])
for o in bpy.data.objects:
    if o.type not in ('MESH', 'CURVE') or re.search(r'\.[jgi]$', o.name): continue
    if o.name in TOPP or R.search(o.name):
        m = grab(o)
        if m: D[o.name] = m
pickle.dump(D, open(sys.argv[-1], 'wb')); print('objekter', len(D), sum(len(f) for _, f in D.values()))
for k in sorted(D): v = D[k][0]*1000; print(k, len(v), ''.join(TOPP.get(k, '-')), (v.min(0)).round().astype(int).tolist(), (v.max(0)).round().astype(int).tolist(), sep='|')
