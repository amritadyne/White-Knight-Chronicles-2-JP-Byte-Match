import sys
A=sys.argv[:]; sys.argv=['x','30']
from sf2 import *
Q='const RefItem& s, const RefItem& t'
AX.clear(); BL=BL.replace("make_item(","RefItem(")
AX.update({'@BODY':['n = 0; e[0] = s; e[1] = t;','n = 0; e[0] = s; e[1] = t; ;','e[0] = s; e[1] = t;','n = 0; (*this)[0] = s; (*this)[1] = t;','n = 0; at(0) = s; at(1) = t;'],
': n(0) {':[': n(0) {','{',': n(0), e() {'],
'@RET':['return new RefBlock<2>(RefItem(ka, *a), RefItem(kb, *b));'],
'struct RefItem { int k;':['struct RefItem { int k;','struct RefItem { u32 k;','struct RefItem { void* k;','struct RefItem { float* k;'],
'int n;\n':['int n;\n','u32 n;\n','void* n;\n'],
'RefItem() : k(0) {}':['RefItem() : k(0) {}','RefItem() : k() {}','RefItem() : k(0), a() {}','explicit RefItem(int z = 0) : k(z) {}'],
'p = 0; } }\n    Arr&':['p = 0; } }\n    Arr&','p = NULL_; } }\n    enum { NULL_ = 0 };\n    Arr&','set(0); } }\n    void set(void* x) { p = x; }\n    Arr&','*(u32*)&p = 0; } }\n    Arr&','*(int*)&p = 0; } }\n    Arr&'],
'    Arr() { fn_00bc3830(this); }':['    Arr() { fn_00bc3830(this); }','    Arr() { fn_00bc3830(&p); }']})
import sf2
sf2.BL=BL.replace('    void set(','    static void put(RefItem& d, const RefItem& t) { d = t; }\n    RefItem& operator[](int i) { return e[i]; }\n    RefItem& at(int i) { return e[i]; }\n    void set(')
for a in A[1:]: main(a)
