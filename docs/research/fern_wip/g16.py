from gt import *
G='/home/user/land/src/game/'
t=open(G+'hkpMultiSphereAgent_closest.cpp').read()
u=t.replace('fn_00dc2958','fn_00dc2bb0').replace('hkpCdPointCollector& o) {\n','hkpCdPointCollector& o) {\n').replace('getClosestPoints(n, b, in, o)','proc(n, b, in, o)')
u=u.replace("hkpCdPointCollector&, hkpCdPointCollector*); int ref;","hkpCdPointCollector&, hkpCdPointCollector*); virtual void proc(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, hkpCdPointCollector&); int ref;"); assert "void proc" in u
L='    setTransformedPos(ms.transform.t, ms.transform, a.motion->transform.t, p);\n'; assert L in u
u=u.replace('extern "C" void fn_','static inline vector float rot(const hkTransform& m, const hkVector4& p) { vector float x = vec_splat(p.v, 0), y = vec_splat(p.v, 1), z = vec_splat(p.v, 2); vector float zero = (vector float){0.0f, 0.0f, 0.0f, 0.0f}; x = vec_madd(x, m.col(0).v, zero); y = vec_madd(y, m.col(1).v, x); return vec_madd(z, m.col(2).v, y); }\nextern "C" void fn_')
A=['ms.transform.t.v = vec_add(a.motion->transform.t.v, r);','ms.swept.c0.v = vec_add(a.motion->swept.c0.v, r);','ms.swept.c1.v = vec_add(a.motion->swept.c1.v, r);']
B=['m.transform.t.v = vec_add(m0.transform.t.v, r);','','']
import itertools
O=[]
for q in itertools.permutations(A):
    O.append(u.replace(L,'    vector float r = rot(ms.transform, p); '+' '.join(q)+'\n'))
    O.append(u.replace(L,'    const hkMotionState& m = *a.motion; vector float r = rot(ms.transform, p); '+' '.join(q).replace('a.motion->','m.')+'\n'))
    O.append(u.replace(L,'    hkVector4 d; d.v = rot(ms.transform, p); '+' '.join(q).replace(', r)',', d.v)')+'\n'))
V('00dc2bb0',O,show=1200)
