#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[58]; u16 a58; char z60[64]; u32 a124; u32 a128; char z132[70]; u16 a202; u16 a204; };
 
extern "C" {
void fn_00bc8cc0(u32, u32, int, int, void*, void*);

extern "C" void fn_0086e264(S* s) { switch (s16(s->a58)) { case 0: { fn_00bc8cc0(s->a128, s->a124, 905, 0, (char*)s + 202, (char*)s + 204); s->a202 = u16(s->a202 + -29); s->a204 = u16(s->a204 + -28); break; } case 1: { fn_00bc8cc0(s->a128, s->a124, 888, 0, (char*)s + 202, (char*)s + 204); s->a204 = u16(s->a204 + -28); s->a202 = u16(s->a202 + -29); return; } default: { return; } } }
}
