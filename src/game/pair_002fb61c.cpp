#include "wkc2.h"
struct NW; struct W1 { char p0[72]; u32 k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; char p0[12]; struct MG* k20; char p1[20]; struct K44* k44; u32 k48; struct K52* k52; char p2[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; char p3[20]; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; u32 k140; struct K144* k144; char p6[28]; struct K176* k176; char p5[8]; struct K188* k188; char p7[16]; struct K208* k208; char p8[36]; struct K248* k248; }; extern GG* g_014fae3c;
struct W4 { char p[8]; u32 k8; char q[20]; float f32; char r[334]; u8 b370; bool ok() const { return k8 && f32 != 0.0f; } bool ok2() const { float h = f32; return k8 && h != 0.0f; } }; struct NW { char p[856032]; u32 x; }; struct K84 { char p[4328]; u32 k4328; }; struct S { char p[278]; u16 h278; char q[424]; u64 a:36, b:1, c:27; };
extern "C" void fn_000dbcac(W4*, float, float, float, float, float, float);
extern "C" void fn_000157d4(SN*, int, u32, int, int);
extern "C" void fn_000faa58(NW*, u32);
extern "C" void fn_001300a0(u32*);
extern "C" void fn_00816108(K84*);
extern "C" int fn_00bc67a0(K208*);
extern "C" void fn_000fb06c(NW*);
extern "C" u8 fn_00bc6790(K248*);
extern "C" void fn_000def70(KA4*);
extern "C" static void __attribute__((noinline)) stub_002ef814(S* p0, float p1) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_002e69c4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" void fn_002fb61c(S* s) { fn_000157d4(g_014a54b8->k76, 0, 64 << 16, 0, 1); W4* d = g_014a54b8->k124; if (!d->ok2()) { d->b370 = 0; fn_000dbcac(d, 0.2f, 0, 0, 0, 1.0f, 0); d->b370 = 1; } stub_002ef814(s, 0.2f); NW* w = g_014a54b8->k128; fn_000faa58(w, (u32)-1); stub_002e69c4(s); fn_001300a0(&w->x); if (s->h278 == 336) { K84* q = g_014fae3c->k84; if (q && q->k4328) fn_00816108(q); } { K208* k2 = g_014fae3c->k208; if (w && k2 && fn_00bc67a0(k2)) fn_000fb06c(w); } if (fn_00bc6790(g_014fae3c->k248)) { if (g_014a54b8->k164) fn_000def70(g_014a54b8->k164); } s->b = 0; }
