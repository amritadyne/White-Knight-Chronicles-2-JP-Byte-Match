#include "wkc2.h"
struct HH { u32 a, b; struct M* k8; }; extern HH* g_014fae3c; struct E { u32 k0, k4; u8 k8, k9; }; struct S { char p[100]; E* k100; u32 k104; }; struct Z { u32 k0; u32** k4; u32*** k8; };
extern "C" struct X* fn_002aeebc(M*);
extern "C" void fn_002bec3c(struct X*, u32, u16*);
extern "C" struct Y* fn_002bdcb4(struct X*, u16);
extern "C" Z* fn_002cd050(struct Y*);
extern "C" u16 fn_002d951c(Z*, u32);
extern "C" void fn_002db9e4(u32, u8);
extern "C" void fn_004e0b90(S* s) { if (!s->k100) return; X* x = fn_002aeebc(g_014fae3c->k8); E* e = s->k100; if (s->k104) for (u32 i = 0; i < s->k104; i++, e++) { if (e->k9) continue; u16 h; fn_002bec3c(x, e->k0, &h); if (h == 0xffff) continue; Y* y = fn_002bdcb4(x, h); if (!y) continue; Z* z = fn_002cd050(y); u16 k = fn_002d951c(z, e->k4); if (k == 0xffff) continue; fn_002db9e4(**z->k4 + (**z->k8)[k], e->k8); } }
