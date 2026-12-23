extern "C" void stub_any();
#include "wkc2.h"
template <class T_00ca43f0> struct Ar_00ca43f0 { T_00ca43f0* d; int n; int cap; T_00ca43f0& operator[](int i) { return d[i]; } };
struct B_00ca43f0 { u8 b; B_00ca43f0(){} B_00ca43f0(const B_00ca43f0& o) { b = o.b; } };
struct T_00ca43f0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual B_00ca43f0 ok(); int z[2]; int cur; int end; };
extern "C" int fn_00ca43f0(T_00ca43f0* t, int n) { if (t->ok().b) { int k = t->end - t->cur; if (n < k) k = n; t->cur += k; if (k == 0 && n != 0) t->cur = t->end + 1; return k; } return 0; }
// as .fn_00ca43f0 00ca43f0
