#include "wkc2.h"
struct NW; struct W1 { char p0[72]; u32 k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; struct K8* k8; char p0[8]; struct MG* k20; char p1[20]; struct K44* k44; u32 k48; struct K52* k52; char p2[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; char p3[16]; struct K112* k112; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; u32 k140; struct K144* k144; char p6[28]; struct K176* k176; char p5[8]; struct K188* k188; char p7[16]; struct K208* k208; char p8[36]; struct K248* k248; }; extern GG* g_014fae3c;
struct AG { u32 a, b; };
extern "C" int fn_0003f9e4(AG*);
extern "C" float fn_0003fa18(AG*);
extern "C" const char* fn_0003faac(AG*);
extern "C" int fn_0003fab4(AG*, int);
extern "C" void fn_000dbcac(W4*, float, float, float, float, float, float);
extern "C" void fn_000dc094(W4*, float, float, float, float, float, float);
extern "C" void fn_000dbd90(W4*);
extern "C" int fn_00343c90(AG* a, int n) { int k = fn_0003f9e4(a); if (n != 2 && k != 3) return 0; float t = 0; if (k != 3) t = fn_0003fa18(a + 1) / 30.0f; switch (k) { case 0: fn_000dbcac(g_014a54b8->k124, t, 0, 0, 0, 0, 0); break; case 1: fn_000dbcac(g_014a54b8->k124, t, 0, 0, 0, 1.0f, 0); break; case 2: fn_000dc094(g_014a54b8->k124, t, 0, 0, 0, 0, 0); break; case 3: fn_000dbd90(g_014a54b8->k124); break; } return 1; }
