#include "wkc2.h"
struct Q { char p[272]; void* t; }; struct S { char p[11056]; bool on; char q[3]; u16 a; u16 id; u8 b, c; char r[286]; Q* m; }; extern "C" { void* fn_00bc8360(void*, u16, int, int); u8 fn_00bca5b0(u8, u8); bool fn_00828164(void*, u8, u8, u8); }
extern "C" {
extern "C" int fn_008a1aa0(S* s) {   if (!s->on) return 0; void* w = fn_00bc8360(s->m->t, s->id, 0, 0); if (!w) return 0; u8 b = s->b, c = s->c; if (!fn_00828164(w, b, c, fn_00bca5b0(b, c))) return 0; s->on = false; *(u32*)&s->a = 0; s->b = 0; s->c = 0; return 1;   }
}
