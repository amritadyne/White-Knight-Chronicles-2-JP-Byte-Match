#include "wkc2.h"
struct T { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual u32 id(int); char z[5072]; }; struct W { char z[49152]; T t[20]; }; struct S { int a, b; W* w; };
extern "C" T* fn_003a1398(S* s, u32 k, int m) { if (k) { T* t = s->w->t; for (int i = 0; i < 20; i++, t++) { if (m == 1 || k != t->id(0)) { if (m == 1 || m == 3 || m == 2) if (k == t->id(1)) return t; } else return t; } } return 0; }
