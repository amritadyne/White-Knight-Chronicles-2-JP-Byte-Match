import os,sys; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e6c6a8'; J=[]
for f in ('',):
 for hd,m in (('const hkVector4* h = T0.c;',m) for m in (3,5,7,25,27,29,31)):
  pass
src=open(S+'/n204.py').read()
exec(src.replace("sy='fn_'+a;","0;").split('0; R=')[0])
G=[(y,l) for y,l in J if l[0].startswith('const hkVector4*') and l[1] in (3,5,7,25,27,29,31)]
J2=[]
for y,l in G:
  for u,v in (('static_cast<hkpCollisionInput&>(lin) = in; lin.config = in.config;','static_cast<hkpCollisionInput&>(lin) = static_cast<const hkpCollisionInput&>(in); lin.config = in.config;'),('const hkpProcessInput& in = *t->world->in; ','const hkpProcessInput* ip = t->world->in; const hkpProcessInput& in = *ip; '),('hkTransform& tr = t->tr;','hkTransform* tq = &t->tr; hkTransform& tr = *tq;'),('hkTransform& tr = t->tr;','hkVector4* tq = t->tr.c;')):
    if u not in y: print('no',u[:30]); continue
    z=y.replace(u,v)
    if 'hkVector4* tq' in v:
      z=re.sub(r' tr\.c\[(\d)\] =',r' tq[\1] =',z).replace('tq[3] = h[3];','tq[3] = h[3]; hkTransform& tr = t->tr;').replace('tq[3] = T0.c[3];','tq[3] = T0.c[3]; hkTransform& tr = t->tr;')
    J2.append((z,(l,v[:50])))
R=run(a,'fn_'+a,J2,HF); keep(a,'fn_'+a,'hk3',R,J2); print([(r[0],J2[r[2]][1]) for r in R][:12])
