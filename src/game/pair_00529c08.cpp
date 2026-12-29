#include "wkc2.h"
struct S; struct K124; struct K264; struct T8; struct EE { char p[124]; K124* k124; char q[136]; K264* k264; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p[108]; E8* k108; }; extern W1* g_014a54b8; struct T { char p[8]; u32 k8; u8 b12; };
extern "C" T* fn_004ad084(K124*);
extern "C" int fn_003df524(K264*, u32);
extern "C" int fn_003e16b0(K264*, u32);
extern "C" int fn_003df308(K264*, u32);
extern "C" int fn_003dee9c(K264*, u32);
extern "C" void fn_003e0800(K264*, u32, int);
extern "C" void fn_003e0d60(K264*, u32, int);
extern "C" void fn_003e0ad0(K264*, u32, int);
extern "C" void fn_003e1d04(K264*, u32, int, int, int);
extern "C" static u8 __attribute__((noinline)) stub_005298fc(S* p0, T* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" int fn_00529c08(S* s) { EE* e = g_014a54b8->k108->k8; K264* h = e->k264; T* t = fn_004ad084(e->k124); if (!t) return 0; u8 v = 6; switch (t->b12) { case 2: v = fn_003df524(h, t->k8) << 1; break; case 3: v = fn_003e16b0(h, t->k8) << 1; break; case 5: v = fn_003df308(h, t->k8) << 1; break; case 4: v = fn_003dee9c(h, t->k8) << 1; break; } if (stub_005298fc(s, t)) switch (t->b12) { case 2: fn_003e0800(h, t->k8, 1); v |= 1; break; case 3: fn_003e0d60(h, t->k8, 1); v |= 1; break; case 5: fn_003e0ad0(h, t->k8, 1); v |= 1; break; case 4: fn_003e1d04(h, t->k8, 1, 0, 0); v |= 1; break; } return v; }
