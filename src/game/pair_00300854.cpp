#include "wkc2.h"
struct NW; struct W1 { char p0[72]; u32 k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; char p0[12]; struct MG* k20; char p1[20]; struct K44* k44; u32 k48; struct K52* k52; char p2[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; char p3[20]; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; u32 k140; struct K144* k144; char p6[28]; struct K176* k176; char p5[8]; struct K188* k188; char p7[16]; struct K208* k208; char p8[36]; struct K248* k248; }; extern GG* g_014fae3c;
struct T1 { char p[72]; void* k72; char p1[184]; void* k260; void* k264; void* k268; void* k272; }; struct T3 { char p[8]; T1* k8; }; struct TX { const char* p; }; extern u32 g_01352830;
struct S { char p[278]; u16 h278; }; extern u8 g_0152df35, g_0152df46, g_0152df48;
extern "C" void fn_000dbcac(W4*, float, float, float, float, float, float);
extern "C" void fn_000c09dc(S*, u16, u32, u32, u32, int);
extern "C" void fn_00074fc0(int, int);
extern "C" void fn_000deec4(KA4*);
extern "C" static void __attribute__((noinline)) stub_002e3494(S* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" void fn_00402b64(void*, int, int, int, int);
extern "C" void fn_005c9914(K136*, int, int, int);
extern "C" void fn_003e0b1c(void*, const char*, int);
extern "C" void fn_0040c634(void*, int);
extern "C" void fn_0040c5fc(void*, int);
extern "C" void fn_00300854(S* s, u32* o) { fn_00074fc0(6199, 3); if (g_014a54b8->k164) fn_000deec4(g_014a54b8->k164); fn_000dbcac(g_014a54b8->k124, 0.5f, 0, 0, 0, 0, 0); *o = 2; if (s->h278 == 321) fn_000c09dc(s, 32, 30101, 0, 0, 5); stub_002e3494(s, 317, 0); T1* w = g_014a54b8->k108->k8; fn_00402b64(w->k272, 1, 3, 0, 0); if (g_014fae3c->k136) fn_005c9914(g_014fae3c->k136, 0, 0, 0); fn_003e0b1c(w->k264, "WorldMapFromGeorama", 0); if (!g_0152df35) g_0152df35 = 1; void* k = g_014a54b8->k108->k8->k260; if (k) { fn_0040c634(k, 0); fn_0040c5fc(k, 0); } if (g_0152df46) { g_0152df46 = 0; g_0152df48 = 0; } }
