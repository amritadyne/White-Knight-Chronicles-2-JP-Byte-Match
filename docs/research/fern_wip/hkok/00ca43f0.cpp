extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct B { u8 b; B(){} B(const B& o) { b = o.b; } };
struct T { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual B ok(); int z[2]; int cur; int end; };
extern "C" int fn_00ca43f0(T* t, int n) { if (t->ok().b) { int k = t->end - t->cur; if (n < k) k = n; t->cur += k; if (k == 0 && n != 0) t->cur = t->end + 1; return k; } return 0; }
// as .fn_00ca43f0 00ca43f0
