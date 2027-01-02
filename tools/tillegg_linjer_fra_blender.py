# Kjør med Blenders Python: python tillegg_linjer_fra_blender.py <Startup.blend> <linjer.pkl>
# Senterlinjene til årene og tarmen (brukes til å tegne lymfebanene og matens vei), og nettene til huden, nesen, øret og fordøyelsen.
import bpy, sys, re, pickle, numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[-2], use_scripts=False)
for c in bpy.data.collections: c.hide_viewport = False
def un(l):
    l.exclude = False; l.hide_viewport = False
    for c in l.children: un(c)
for vl in bpy.context.scene.view_layers: un(vl.layer_collection)
for o in bpy.data.objects: o.hide_viewport = False
LIN = re.compile(r'(saphenous|basilic|cephalic|femoral|iliac|jugular|subclavian|brachiocephalic|axillary|popliteal|azygos|Lumbar|cubital|tibial|brachial|testicular|ovarian|gonadal|thoracic|mesenteric|splenic|portal|lingual|hepatic|gastric|rectal|colic) ?(vein|artery)s?|aorta|^Jejunum|^Ileum|duct|arch of foot|venous network|retinal|ciliary|nasal|septal|ethmoidal|olfactory|optic|ophthalmic|Internal carotid|vorticose|labial|palat', re.I)
NET = re.compile(r'^(Auricle|Concha|Nasal|Major alar|Minor alar|Lateral process of nasal|Ethmoid|Inferior nasal|Sinus of|Maxillary|Anterior cells|Middle cells|Posterior cells|Vomer|Maxilla|Palatine|Sphenoid|Frontal bone|Mandible|Hyoid|Tongue|Uvula|Gingiva|Soft pal|Tensor veli|Levator veli|Pharyn|Epiglottis|Thyroid cart|Cricoid|Esoph|Oesoph|Stomach|Duodenum|Jejunum|Ileum|Vermiform|.*colon|.*taenia|Rect|Anal|.*liver|.*Liver|Gallbladder|Pancreas|Parotid|Sublingual gl|Submandibular gl|Accessory parotid|\(Accessory|.*(incisor|canine|molar)|.*[Nn]asal concha|.*mucosa|.*sphincter|Trachea|Cartilage of auditory|External acoustic|Auditory tube|Tympanic|Malleus|Incus|Stapes|Cochlea|Vestibule|Temporal bone|Tensor tympani|Stapedius|.*semicircular|Greater omentum|Lesser omentum|Mesocolon|.*constrictor.*|Genioglossus|Hyoglossus|Styloglossus|Geniohyoid|Mylohyoid|Palatine tonsil|.*papill.*|.*hypoph.*|Kidney|Supra|Diaphragm|Larynx|Nose.*|External nose.*|Ear.*)', re.I)
curves = [o for o in bpy.data.objects if o.type == 'CURVE' and LIN.search(o.name) and not re.search(r'\.[jgist]$', o.name)]
hel = {}
dg = bpy.context.evaluated_depsgraph_get()
def grab(ob):
    e = ob.evaluated_get(dg); me = e.to_mesh()
    if me is None or not len(me.vertices): return
    me.calc_loop_triangles(); mw = np.array(ob.matrix_world); nt = len(me.loop_triangles)
    co = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', co); co = np.c_[co.reshape(-1, 3), np.ones(len(co)//3)] @ mw.T
    t = np.empty(nt*3, np.int32); me.loop_triangles.foreach_get('vertices', t); t = t.reshape(-1, 3)
    if np.linalg.det(mw[:3, :3]) < 0: t = t[:, ::-1].copy()
    return (np.c_[co[:, 0], co[:, 2], -co[:, 1]], t) if nt else None
for o in bpy.data.objects:
    hud = any(c.name == '9: Regions of human body' for c in o.users_collection)
    if o.type in ('MESH', 'CURVE') and not re.search(r'\.[jgiste]$|\.[oe]\d?[lr]$', o.name) and (NET.match(o.name) or hud):
        m = grab(o)
        if m: hel[('HUD:' if hud else '') + o.name] = m
for o in curves: o.data.bevel_depth = 0; o.data.extrude = 0; o.data.bevel_object = None
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); lin = {}
for o in curves:
    e = o.evaluated_get(dg); me = e.to_mesh()
    if me is None or not len(me.vertices): continue
    mw = np.array(o.matrix_world); co = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', co); co = np.c_[co.reshape(-1, 3), np.ones(len(co)//3)] @ mw.T
    v = np.c_[co[:, 0], co[:, 2], -co[:, 1]]; nx = {a: b for a, b in (x.vertices[:] for x in me.edges)}; ut = []
    for s in sorted(set(nx) - set(nx.values())):
        p = [s]
        while p[-1] in nx: p.append(nx[p[-1]])
        ut.append(v[p])
    if ut: lin[o.name] = ut
pickle.dump((lin, hel), open(sys.argv[-1], 'wb')); print('linjer', len(lin), 'nett', len(hel))
