extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b693cc> struct Ar_00b693cc { T_00b693cc* d; int n; int cap; T_00b693cc& operator[](int i) { return d[i]; } };
struct O_00b693cc { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual u32 go(O_00b693cc**, u32); };
struct AA_00b693cc { int cap; int n; O_00b693cc** a; O_00b693cc** b() { return a; } O_00b693cc** e() { return a + n; } };
struct T_00b693cc { int z[56]; AA_00b693cc l; };
extern "C" u32 fn_00b693cc(T_00b693cc* t, O_00b693cc** o, u32 n) { u32 c = 0; if (n) { AA_00b693cc* l = &t->l; *o = (O_00b693cc*)t; c = 1; o++; n--; O_00b693cc** e = l->e(); for (O_00b693cc** p = l->b(); p != e; p++) { u32 k = (*p)->go(o, n); n -= k; o += k; c += k; } } return c; }
// as .fn_00b693cc 00b693cc
