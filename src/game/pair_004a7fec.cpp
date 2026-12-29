#include "wkc2.h"
struct W1 { char p[108]; struct T3* k108; char q[16]; struct D8* k128; char q2[20]; struct M152* k152; }; struct T3 { u32 a, b; struct T1* k8; }; extern W1* g_014a54b8;
struct T1 { char p[68]; struct M* k68; }; struct R { u32 a, k4; }; struct E { u32 a, b, k8, k12, k16; u32* k20; u32 k24; char p[28]; }; struct S { u32 k0; struct H* k4; u32 k8; E* k12; u32 k16, k20; };
extern "C" u32 fn_00033138(H*, u32, int);
extern "C" R* fn_00439224(M*, u32);
extern "C" bool fn_004a7fec(S* s) { H* h = s->k4; if (!h) return false; E* e = s->k12; if (!e) return false; M* m = g_014a54b8->k108->k8->k68; for (u32 i = 0; i < s->k20; i++, e++) { e->k8 = fn_00033138(h, e->k8, 1); e->k16 = fn_00033138(h, e->k16, 1); u32* p = e->k20; for (u32 j = 0; j < e->k24; j++, p++) *p = fn_00439224(m, *p)->k4; } return true; }
