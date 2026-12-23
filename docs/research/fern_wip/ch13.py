import ch12; from ch12 import *
import ch11
o=ch12.o; C.clear()
Vt='typedef __vector float vf;\nstruct V4 { float x, y, z, w; V4& operator=(const V4& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } };\nstruct M3 { vf a, b, c; M3& operator=(const M3& o) { c = o.c; a = o.a; b = o.b; return *this; } };'
Q={'n':lambda s:s,'i':lambda s:s.replace('(Rx*)t','(Rx*)(int)t'),
 'r':lambda s:s.replace('Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); }','Op(Rx* const& q) : p(q) { if (q) fn_00b2df78(p); }').replace('h((Rx*)t)','h((Rx* const&)t)'),
 's':lambda s:s.replace(', h((Rx*)t) {',', h(0) { h.p = (Rx*)t; if (t) fn_00b2df78(t); '),
 'c':lambda s:s.replace('T(Tb* t);','T(Tb* const& t);').replace('T::T(Tb* t)','T::T(Tb* const& t)').replace('P2Tb','RKP2Tb'),
 'o':lambda s:s.replace('T(Tb* t);','T(const Ot& t);').replace('T::T(Tb* t)','T::T(const Ot& t)').replace('P2Tb','RK2Ot').replace('struct T :','struct Ot { Tb* q; Tb* operator->() const { return q; } };\nstruct T :').replace('(Rx*)t','(Rx*)t.q')}
for x in ('00b653c0','00b658a4'):
    C[x]=[]
    for l,s in o[x]:
        if 'L2' in s or 'L0' in s: continue
    for l,s in o[x]:
        s=s.replace('struct V4 { float x, y, z, w; };\nstruct M3 { V4 a, b, c; };',Vt)
        for k,f in Q.items(): C[x].append((l+k,f(s)))
if __name__=='__main__':
    flags(['-O3'])
    for a in C: go(a,C[a],8,60)
