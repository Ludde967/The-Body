# Kjør med Blenders Python (pip install bpy): python nerver_hent_fra_blender.py <Startup.blend> <dump.pkl>
# Leser senterlinjene til alle nervene fra Z-Anatomy («7: Nervous system & Sense organs»), og nettene til ryggmargen, hjernen, hjertet,
# aorta og skjelettet, og skriver dem til en pickle. Nervene i Z-Anatomy er bare 1 mm tykke, så rørene lages på nytt i nerver_pakk.py.
import bpy, sys, os, re, pickle, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from organer_definisjoner import FRONTAL, PARIETAL, TEMPORAL, OCCIPITAL
BLEND, OUT = sys.argv[-2], sys.argv[-1]
bpy.ops.wm.open_mainfile(filepath=BLEND, use_scripts=False)
for c in bpy.data.collections: c.hide_viewport = False
def un(lc):
    lc.exclude = False; lc.hide_viewport = False
    for c in lc.children: un(c)
for vl in bpy.context.scene.view_layers: un(vl.layer_collection)
nerves = [ob for ob in list(bpy.data.collections['7: Nervous system & Sense organs'].all_objects) if ob and not re.search(r'\.[jgi]$', ob.name)]
curves = [ob for ob in nerves if ob.type == 'CURVE']
for ob in list(bpy.data.objects): ob.hide_viewport = False
for ob in curves: ob.data.bevel_depth = 0; ob.data.extrude = 0; ob.data.bevel_object = None   # bare senterlinjen
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
def coords(ob, me):
    mw = np.array(ob.matrix_world); co = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', co)
    co = (np.c_[co.reshape(-1, 3), np.ones(len(co)//3)] @ mw.T)[:, :3]
    return np.c_[co[:, 0], co[:, 2], -co[:, 1]], mw   # Z opp -> Y opp
lines, mesh = {}, {}
for ob in curves:
    e = ob.evaluated_get(dg); me = e.to_mesh()
    if me is None or not len(me.vertices): continue
    v, _ = coords(ob, me); nxt = {a: b for a, b in (e_.vertices[:] for e_ in me.edges)}; parts = []
    for s in sorted(set(nxt) - set(nxt.values())):
        p = [s]
        while p[-1] in nxt: p.append(nxt[p[-1]])
        parts.append(v[p])
    e.to_mesh_clear()
    if parts: lines[ob.name] = parts
def grab(ob, key=None):
    e = ob.evaluated_get(dg); me = e.to_mesh()
    if me is None: return
    me.calc_loop_triangles(); v, mw = coords(ob, me)
    nt = len(me.loop_triangles); tri = np.empty(nt*3, np.int32); me.loop_triangles.foreach_get('vertices', tri); e.to_mesh_clear(); tri = tri.reshape(-1, 3)
    if np.linalg.det(mw[:3, :3]) < 0: tri = tri[:, ::-1].copy()
    if nt: mesh[key or ob.name] = (v.astype(np.float32), tri)
cortex = set(FRONTAL + PARIETAL + TEMPORAL + OCCIPITAL + ['Precentral gyrus'])
keep = re.compile(r'cerebell|lobule|vermis|culmen|declive|flocculus|^(Midbrain|Pons|Medulla oblongata)\.|White matter of spinal cord|Spinal ganglion|Ganglia of symp|(Motor|Sensory) root of trig|^Cochlear nerve$|parietal lobule', re.I)
for ob in nerves:
    if ob.type == 'MESH' and (keep.search(ob.name) or re.sub(r'\.[lr]$', '', ob.name) in cortex): grab(ob)
for n in ['Left ventricle', 'Right ventricle', 'Left atrium', 'Right atrium', 'Superior vena cava', 'Pulmonary trunk', 'Ascending aorta', 'Aortic arch', 'Thoracic aorta', 'Brachiocephalic trunk', 'Right subclavian artery', 'Left subclavian artery', 'Diaphragm']: grab(bpy.data.objects[n])
skip = re.compile(r'Sinus|foramen|canal|\.j$|\.g$|\.i$|cartilage', re.I)
for ob in list(bpy.data.collections['1: Skeletal system'].all_objects):
    if ob.type == 'MESH' and len(ob.data.polygons) and not skip.search(ob.name): grab(ob, 'BONE:' + ob.name)
pickle.dump((lines, mesh), open(OUT, 'wb'))
print('nerver', len(lines), 'nett', len(mesh))
