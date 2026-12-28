#include "wkc2.h"
struct TT { char p[404]; void* h; }; struct S { char z[8]; TT t; char q[6004]; char s[256]; u8 b[3]; u8 n; }; extern "C" { void fn_00bc7ba0(u8, void*, void*, void*, int); int fn_00bc7bb0(u8, void*, void*, int); void fn_00044d28(TT*, void*, int, int, u32, int, int, int, int); }
extern "C" {
extern "C" void fn_005f31a4(S* s, void* a, void* b, u16 c) { TT* t = &s->t; if (!t) return; void* h = t->h; if (s->n <= c) return; if (b) fn_00bc7ba0(s->b[c], b, a, s->s, 0); else fn_00bc7bb0(s->b[c], a, s->s, 0); fn_00044d28(t, h, 361, 1, c + 1, -3, 0, 0, 0); }
}
