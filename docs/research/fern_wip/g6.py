from gt import *
G='/home/user/land/src/game/'
t=open(G+'hkpGroupCollisionFilter_shapes.cpp').read(); i=t.index('extern "C" hkBool stub_00f2c3d0'); H=t[:i]; L=t[i:]
for a in ['00f2cb08','00f2d330','00f2bc48']:
    if a=='00f2bc48': V(a,[H+'extern "C" hkBool fn_00f2bc48(const hkpGroupCollisionFilter* t, u32 a, u32 b) { return t->isCollisionEnabled(a, b); }\n']); continue
    j=L.index('extern "C" hkBool stub_'+a); k=L.index('extern "C"',j+5); V(a,[H+L[j:k].replace('stub_','fn_')])
t=open(G+'hkpMultiSphereAgent_closest.cpp').read()
u=t.replace('fn_00dc2958','fn_00dc2bb0').replace('hkpCdPointCollector& o) {\n','hkpCdPointCollector& o, hkpCdPointCollector* st) {\n').replace('getClosestPoints(n, b, in, o)','linearCast(n, b, in, o, st)')
u=u.replace('setTransformedPos(ms.transform.t,','setTransformedPos(d,').replace('    setT','    hkVector4 d; setT')
print(u[-900:])
V('00dc2bb0',[u])
