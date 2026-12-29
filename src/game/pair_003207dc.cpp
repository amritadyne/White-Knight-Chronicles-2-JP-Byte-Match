#include "wkc2.h"
struct NW; struct W1 { char p0[72]; u32 k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; char p0[12]; struct MG* k20; char p1[20]; struct K44* k44; u32 k48; struct K52* k52; char p2[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; char p3[20]; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; u32 k140; struct K144* k144; char p6[28]; struct K176* k176; char p5[8]; struct K188* k188; char p7[16]; struct K208* k208; char p8[36]; struct K248* k248; }; extern GG* g_014fae3c;
struct S { char p[290]; u16 h290; u16 h292; u8 b294; }; struct C { u32 k0; S* k4; }; extern u8 g_0152df46, g_0152df48;
extern "C" void fn_000dbcac(W4*, float, float, float, float, float, float);
extern "C" void fn_000c09dc(S*, u16, u32, u32, u32, int);
extern "C" void fn_002e2804(S*);
extern "C" void fn_002e2dc4(S*, int, float, float, float);
extern "C" void fn_003207dc(C* c, int a, int b) { S* s = c->k4; if (s->h290 == 308) { if (s->b294) { g_0152df46 = 1; g_0152df48 = 0; fn_000c09dc(s, 2, 10302, 0, 0, 5); } else { fn_000c09dc(s, 2, 10304, 0, 0, 5); if (b) fn_000dbcac(g_014a54b8->k124, 1.5f, 0, 0, 0, 0, 0); } } else if (s->h290 == 319) fn_000c09dc(s, 2, 10315, 0, 0, 5); else if (s->h290 == 326) fn_000c09dc(s, 2, 10323, 0, 0, 5); if (a) { fn_002e2804(s); fn_002e2dc4(s, -1, -1.0f, -1.0f, -1.0f); } }
