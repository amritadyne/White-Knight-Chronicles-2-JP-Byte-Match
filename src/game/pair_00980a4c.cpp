#include "wkc2.h"
struct O { char p[1248]; u32 k; }; struct E { O* o; u32 on; char p[28]; }; struct S { char p[524]; E e[256]; char q[42168]; u32 c; }; 
extern "C" {
extern "C" int fn_00980a4c(S* s) { s->c += 16; if (s->c <= 0x1000000) s->c = 0x1000000; else if (s->c > 0x1fffffe) s->c = 0x1000000; E* e = s->e; for (s16 i = 0; i < 256; i++, e++) { if (e->on && e->o && e->o->k && s->c == e->o->k) return 0; } return 1; }
}
