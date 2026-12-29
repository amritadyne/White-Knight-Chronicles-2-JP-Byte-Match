#include "wkc2.h"
struct NW; struct W1 { char p0[72]; u32 k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; struct K8* k8; char p0[8]; struct MG* k20; char p1[20]; struct K44* k44; u32 k48; struct K52* k52; char p2[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; char p3[16]; struct K112* k112; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; u32 k140; struct K144* k144; char p6[28]; struct K176* k176; char p5[8]; struct K188* k188; char p7[16]; struct K208* k208; char p8[36]; struct K248* k248; }; extern GG* g_014fae3c;
struct AG { u32 a, b; };
extern "C" int fn_0003f9e4(AG*);
extern "C" float fn_0003fa18(AG*);
extern "C" const char* fn_0003faac(AG*);
extern "C" int fn_0003fab4(AG*, int);
extern "C" void fn_0001cd30(S2*, float, float);
extern "C" void fn_002e2950(W0*, int, float, float, float);
extern "C" void fn_002ef7b4(W0*, float);
extern "C" void fn_0002007c(S2*, float, int);
extern "C" int fn_00340c90(AG* a, int n) { W0* w = g_014fae3c->k0; S2* s = g_014a54b8->k120; int k = fn_0003f9e4(a++); float t = 3.0f; if (n > 1) t = fn_0003fa18(a++); float u = 1.0f; if (n > 2) u = fn_0003fa18(a); switch (k) { case 0: fn_0002007c(s, t, -1); break; case 1: fn_0001cd30(s, u, t); break; case 2: fn_002e2950(w, 0, 0, 0, t); fn_002ef7b4(w, t); break; } return 1; }
