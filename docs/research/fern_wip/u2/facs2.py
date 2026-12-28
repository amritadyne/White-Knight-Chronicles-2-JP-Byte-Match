import sys; sys.argv=['x','1']
import fac,shutil,random; from fac import S,itertools
s=fac.AX
s['ic']+=['RefItem() : k() {} RefItem(int k_, const Arr& a_) : k(k_), a(a_) {}','RefItem(int k_ = 0) : k(k_) {} RefItem(int k_, const Arr& a_) : k(k_), a(a_) {}','RefItem() {} RefItem(int k_, const Arr& a_) : k(k_), a(a_) {}']
s['cl']+=['if (p) { fn_00bc3750(p); u32 z = 0; p = (void*)z; }','{ Arr* a = (Arr*)(u32)this; if (a->p) { fn_00bc3750(a->p); a->p = 0; } }','rel_(&p);','{ u32 q = (u32)this; Arr* a = (Arr*)q; a->clear(); }']
s['bc']+=['(const RefItem& t) { n = 0; for (int i = 0; i < 1; i++) e[i] = t; }','(const RefItem& t) : n() { n = 0; e[0] = t; }','(const RefItem& t) { n = 0; n = 0; e[0] = t; }']
J=[k for k in itertools.product(*[range(len(v)) for v in s.values()]) if k[1]==4 and k[-1]<5 and k[2]==0]
random.Random(4).shuffle(J)
R=fac.run('00be0924',2,J=J[:1300])
