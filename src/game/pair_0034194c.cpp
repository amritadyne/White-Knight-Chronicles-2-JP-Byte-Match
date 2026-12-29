#include "wkc2.h"
struct NW; struct W1 { char p0[72]; u32 k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; struct K8* k8; char p0[8]; struct MG* k20; char p1[20]; struct K44* k44; u32 k48; struct K52* k52; char p2[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; char p3[16]; struct K112* k112; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; u32 k140; struct K144* k144; char p6[28]; struct K176* k176; char p5[8]; struct K188* k188; char p7[16]; struct K208* k208; char p8[36]; struct K248* k248; }; extern GG* g_014fae3c;
struct T1 { char p[36]; void* k36; u32 k40; char p0[28]; void* k72; char p1[52]; void* k128; char p2[128]; void* k260; void* k264; void* k268; void* k272; void* k276; char p3[40]; void* k320; }; struct T3 { char p[8]; T1* k8; }; struct TX { const char* p; }; extern u32 g_01352830;
struct AG { u32 a, b; };
extern "C" int fn_0003f9e4(AG*);
extern "C" float fn_0003fa18(AG*);
extern "C" const char* fn_0003faac(AG*);
extern "C" int fn_0003fab4(AG*, int);
extern "C" u8 fn_0054d808();
extern "C" int fn_003d23d0(void*, u32, int);
extern "C" int fn_003d2308(void*);
extern "C" int fn_003d1b58(void*, u32, int);
extern "C" int fn_003d1d24(void*);
extern "C" int fn_0034194c(AG* a) { int k = fn_0003f9e4(a++); void* m = g_014a54b8->k108->k8->k276; u8 f = fn_0054d808(); switch (k) { case 0: fn_0003fab4(a, fn_003d2308(m)); break; case 1: { int r = fn_003d23d0(m, fn_0003f9e4(a), 0); fn_0003fab4(a + 1, r); break; } case 10: { int r = 0; if (f) r = fn_003d1d24(m); fn_0003fab4(a, r); break; } case 11: { int r = 0; if (f) r = fn_003d1b58(m, fn_0003f9e4(a++), 0); fn_0003fab4(a, r); break; } } return 1; }
