#include "wkc2.h"
#include "wkc2.h"
struct E { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual u32 id(); char z[876]; }; struct W { char z[152688]; E e[80]; }; struct S { char z[8]; W* w; };
extern "C" E* fn_003a1ae0(S* s, u32 id) { E* e = s->w->e; for (int i = 0; i < 80; i++, e++) if (e->id() == id) return e; return 0; }
