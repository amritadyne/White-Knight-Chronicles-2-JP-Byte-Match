import sys
A=sys.argv[:]; sys.argv=['x','30']
from sf2 import *
Q='const RefItem& s, const RefItem& t'
AX.clear()
AX.update({'@BODY':['n = 0; e[0] = s; e[1] = t;','n = 0; set(0, s); set(1, t);','n = 0; for (int i = 0; i < 1; ++i) e[i] = s; e[1] = t;','n = 0; RefItem* q = e; q[0] = s; q[1] = t;','n = 0; RefItem* q = e; *q++ = s; *q = t;','n = 0; put(e[0], s); put(e[1], t);','n = 0; e[0].k = s.k; e[0].a = s.a; e[1].k = t.k; e[1].a = t.a;'],
': n(0) {':[': n(0) {','{'],
'@RET':['return new RefBlock<2>(RefItem(ka, *a), RefItem(kb, *b));','return new RefBlock<2>(make_item(ka, *a), RefItem(kb, *b));','return new RefBlock<2>(make_item(ka, *a), make_item(kb, *b));'],
'~RefItem() {} ':['~RefItem() {} ','','RefItem& operator=(const RefItem& o) { k = o.k; a = o.a; return *this; } '],
'void clear() { if (p) { fn_00bc3750(p); p = 0; } }':['void clear() { if (p) { fn_00bc3750(p); p = 0; } }','void clear() { if (p != 0) { fn_00bc3750(p); p = 0; } }','void clear() { void* q = p; if (q) { fn_00bc3750(q); p = 0; } }','void clear() { rel_(&p); }','void clear() { if (p) { fn_00bc3750(p); p = (void*)0; } return; }'],
'RefItem() : k(0) {}':['RefItem() : k(0) {}','RefItem() { k = 0; }'],
'if (this != &o) { clear(); p = o.p; if (p) fn_00bc37f0(p); } return *this;':['if (this != &o) { clear(); p = o.p; if (p) fn_00bc37f0(p); } return *this;','if (this != &o) { if (p) { fn_00bc3750(p); p = 0; } p = o.p; if (p) fn_00bc37f0(p); } return *this;','if (this == &o) return *this; clear(); p = o.p; if (p) fn_00bc37f0(p); return *this;']})
import sf2
sf2.BL=BL.replace('    void set(','    static void put(RefItem& d, const RefItem& t) { d = t; }\n    void set(')
for a in A[1:]: main(a)
