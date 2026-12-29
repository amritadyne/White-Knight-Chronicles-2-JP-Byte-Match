#include "wkc2.h"
struct NW; struct W1 { char p0[72]; u32 k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; char p0[12]; struct MG* k20; char p1[20]; struct K44* k44; u32 k48; struct K52* k52; char p2[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; char p3[20]; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; u32 k140; struct K144* k144; char p6[28]; struct K176* k176; char p5[8]; struct K188* k188; char p7[16]; struct K208* k208; char p8[36]; struct K248* k248; }; extern GG* g_014fae3c;
struct T1 { char p[72]; void* k72; char p1[184]; void* k260; void* k264; void* k268; void* k272; }; struct T3 { char p[8]; T1* k8; }; struct TX { const char* p; }; extern u32 g_01352830;
struct W4 { char p[8]; u32 k8; }; struct NW { char p[856760]; u64 w; bool fl() const { if ((w >> 6) & 1) return true; return false; } }; struct S { char p[276]; u16 h276; }; struct A6 { u16 v[6]; }; struct AT { char p[158]; A6 a; }; extern const AT g_011b49f0;
extern "C" u32 fn_0001470c(SN*, int);
extern "C" int fn_000148c0(SN*, u32, int);
extern "C" u32 fn_0023847c();
extern "C" u64 fn_000166fc(SN*, u32, u32, int, int, int);
extern "C" u8 fn_003df344(void*, const char*);
extern "C" static u8 __attribute__((noinline)) stub_002e3934(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" int fn_002fa7bc(S* s, u8* o) { NW* w = g_014a54b8->k128; if (!w) return 0; SN* n = g_014a54b8->k76; if (!n) return 0; int st = fn_000148c0(n, fn_0001470c(n, 1), 1); if (fn_003df344(g_014a54b8->k108->k8->k264, "DisableChat")) return 0; if (g_014a54b8->k124->k8) return 0; if (stub_002e3934(s)) return 0; if (w->fl()) return 0; if (st != 1 && st != 2 && st != 4 && st != 32 && st != 8 && st != 2048) return 0; u64 x = fn_000166fc(n, (u32)-1, fn_0023847c(), 0, 0, 1); if (o) *o = 0; if (!(x & 128)) return 0; A6 a = g_011b49f0.a; for (u16* p = a.v; *p; p++) if (*p == s->h276) return 1; return 0; }
