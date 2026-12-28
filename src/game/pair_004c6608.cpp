#include "wkc2.h"
struct O { char p[29]; u8 off; }; struct E { u8 on; char p[11]; u32 k; u32 y; }; struct S { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void go(void*, int); u32 z[2]; u32 a; O** o; E* e; u16 n; }; extern "C" void fn_004c8f2c(O*, u32, u32);
extern "C" {
extern "C" void fn_004c6608(S* s, void* a) { for (int i = 0; i < s->n; i++) { O* o = s->o[i]; if (o->off) continue; E* e = &s->e[i]; if (e->on) s->go(a, i); else fn_004c8f2c(o, s->a, e->k); } }
}
