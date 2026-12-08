# Kjør med Blenders Python (pip install bpy): python muskler_hent_fra_blender.py. Leser Z-Anatomy/Startup.blend og skriver dump.pkl.
import bpy, sys, numpy as np, json, re
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from muskler_definisjoner import M, DECOR_TENDON
bpy.ops.wm.open_mainfile(filepath='/tmp/za/Z-Anatomy/Startup.blend')
def grab(o):
    me=o.data; me.calc_loop_triangles()
    if o.modifiers: print('MODS', o.name, [m.type for m in o.modifiers])
    mw=o.matrix_world
    co=np.empty(len(me.vertices)*3,dtype=np.float64); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    co=np.c_[co,np.ones(len(co))]@np.array(mw).T; co=co[:,:3]
    out=np.c_[co[:,0],co[:,2],-co[:,1]].astype(np.float32)
    nt=len(me.loop_triangles); tri=np.empty(nt*3,dtype=np.int32); me.loop_triangles.foreach_get('vertices',tri)
    mi=np.empty(nt,dtype=np.int32); me.loop_triangles.foreach_get('material_index',mi)
    mats=[(m.name if m else '') for m in me.materials]
    ten=np.array([1 if (mats and mats[i]=='Tendon') else 0 for i in range(len(mats))]+[0],dtype=np.uint8)
    tf=ten[np.clip(mi,0,len(mats))] if mats else np.zeros(nt,np.uint8)
    return out, tri.reshape(-1,3), tf
D={}
need=set()
for mm in M:
    for p in mm['parts']: need.add(p+('.r' if mm['paired'] else ''))
for p in DECOR_TENDON: need.add(p+'.r' if p+'.r' in bpy.data.objects else p)
for n in sorted(need):
    o=bpy.data.objects.get(n)
    if not o or o.type!='MESH': print('MISSING',n); continue
    D[n]=grab(o)
# insertions (right side + unpaired)
ins={}
for o in bpy.data.collections['2: Muscular insertions'].all_objects:
    if o.type!='MESH' or not len(o.data.polygons): continue
    mt=re.match(r'^(.*)\.([oe])(\d*)([lr]?)$', o.name)
    if not mt: print('INS?',o.name); continue
    base,k,_,s=mt.groups()
    if s=='l': continue
    ins.setdefault(base,[]).append((k,o.name)); D['INS:'+o.name]=grab(o)
# bones
skip=re.compile(r'Sinus|foramen|canal|\.j$|\.g$',re.I)
bones=[o for o in bpy.data.collections['1: Skeletal system'].all_objects if o.type=='MESH' and len(o.data.polygons) and not skip.search(o.name)]
for o in bones: D['BONE:'+o.name]=grab(o)
import pickle; pickle.dump({'D':D,'ins':ins},open('/tmp/work/dump.pkl','wb'))
print('bones',len(bones), sum(len(D['BONE:'+o.name][1]) for o in bones))
print('ins bases', len(ins)); print(sorted(ins)[:400])
