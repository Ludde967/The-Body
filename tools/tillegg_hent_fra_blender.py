# Kjør med Blenders Python (pip install bpy): python tillegg_hent_fra_blender.py <Startup.blend> <dump.pkl>
# Henter leddene og leddbåndene, lymfeknutene, hjernen og ryggmargen og øyet fra Z-Anatomy, til tillegg_pakk.py.
import bpy, sys, re, pickle, numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[-2], use_scripts=False)
for c in bpy.data.collections: c.hide_viewport = False
def un(l):
    l.exclude = False; l.hide_viewport = False
    for c in l.children: un(c)
for vl in bpy.context.scene.view_layers: un(vl.layer_collection)
for o in bpy.data.objects: o.hide_viewport = False
SAMLINGER = ['3: Joints', '6: Lymphoid organs', '7: Nervous system & Sense organs']
# Fra andre samlinger: omgivelsene til lymfesystemet, øyemusklene, hypofysen og årene i øyehulen
EKSTRA = re.compile(r'^(Superior vena cava|Left brachiocephalic vein|Right brachiocephalic vein|(Left |Right )?(internal jugular|subclavian) vein.*|Ascending aorta|Aortic arch|Thoracic aorta|Abdominal aorta|Trachea|Spleen'
    r'|(Superior|Inferior|Medial|Lateral) rectus( muscle)?\.[lr]|(Superior|Inferior) oblique( muscle)?\.[lr]|Levator palpebrae superioris( muscle)?\.[lr]|Adenohypophysis|Neurohypophysis|Pineal gland|Optic nerve.*|Ophthalmic artery.*|Common tendinous ring.*|.*trochlea of .*|(Superior|Inferior) tarsus.*|Orbicularis oculi.*|Azygos vein)$', re.I)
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
for o in bpy.data.objects:
    if o.type not in ('MESH', 'CURVE') or re.search(r'\.[jgi]$', o.name): continue
    sam = {c.name for c in o.users_collection}
    hoved = bool(sam & set(SAMLINGER)) and (o.type == 'MESH')
    if hoved or EKSTRA.match(o.name):
        m = grab(o)
        if m: D[o.name] = m
pickle.dump(D, open(sys.argv[-1], 'wb')); print('objekter', len(D), 'trekanter', sum(len(f) for _, f in D.values()))
