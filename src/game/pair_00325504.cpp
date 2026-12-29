#include "wkc2.h"
struct NW; struct W1 { char p0[72]; u32 k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; struct K8* k8; char p0[8]; struct MG* k20; char p1[20]; struct K44* k44; u32 k48; struct K52* k52; char p2[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; char p3[20]; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; u32 k140; struct K144* k144; char p6[28]; struct K176* k176; char p5[8]; struct K188* k188; char p7[16]; struct K208* k208; char p8[36]; struct K248* k248; }; extern GG* g_014fae3c;
struct L { char p[2012]; u32 hi:30, f1:1, f0:1; }; struct N9 { char p[21216]; L l; }; struct NW { char p[856012]; N9* n; L* gl() { return n ? &n->l : 0; } }; struct T1 { char p[36]; void* k36; }; struct T3 { char p[8]; T1* k8; }; struct C { char p[276]; u16 h276; }; struct S { u32 k0; C* k4; }; struct K44 { char p[1480]; u64 w; bool fl() const { if ((w >> 25) & 1) return true; return false; } }; struct BX;
extern "C" u32 fn_00470d20(void*);
extern "C" u32 fn_00470d18(void*);
extern "C" u32 fn_00470d30(void*);
extern "C" u32 fn_00470d28(void*);
extern "C" u32 fn_00470d50(void*);
extern "C" u32 fn_00470d48(void*);
extern "C" u32 fn_00470d60(void*);
extern "C" u32 fn_00470d58(void*);
extern "C" static void __attribute__((noinline)) stub_003215b8(S* p0, u32 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static void __attribute__((noinline)) stub_003214c8(S* p0, u32 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" BX* fn_002aeebc(void*);
extern "C" void fn_002c00b8(BX*);
extern "C" void fn_002c00ec(BX*);
extern "C" static u8 __attribute__((noinline)) stub_00320950(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" void fn_001440cc();
static inline bool ck(S* s) { if (s->k4->h276 == 314) return g_014fae3c->k44->fl(); return true; }
static inline bool ck2(S* s) { if (s->k4->h276 != 314) return true; if (g_014fae3c->k44->fl()) return true; return false; }
static inline bool ck3(S* s, K44* g) { if (s->k4->h276 != 314) return true; return g->fl(); }
extern "C" void fn_00325504(S* s, int a, int b, int c) { void* k = g_014a54b8->k108->k8->k36; stub_003215b8(s, fn_00470d20(k), fn_00470d18(k)); stub_003214c8(s, fn_00470d30(k), fn_00470d28(k)); stub_003215b8(s, fn_00470d50(k), fn_00470d48(k)); stub_003214c8(s, fn_00470d60(k), fn_00470d58(k)); if (g_014fae3c->k8) { BX* x = fn_002aeebc(g_014fae3c->k8); if (x) { bool z = b != 0; if (!b) { K44* g = g_014fae3c->k44; if (s->k4->h276 == 314) { if (g->fl()) z = true; } else z = true; } if (z) { if (!c) fn_002c00ec(x); fn_002c00b8(x); } } } if (a) { L* l = g_014a54b8->k128->gl(); if (stub_00320950(s) && l->f1) fn_001440cc(); } }
