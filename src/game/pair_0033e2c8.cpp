#include "wkc2.h"
struct NW; struct W1 { char p0[72]; u32 k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct W0 { char p[704]; u64 w; bool fl() const { if ((w >> 27) & 1) return true; return false; } }; struct K84 { char p[4725]; bool b4725; }; struct GG { struct W0* k0; struct HH* k4; struct K8* k8; char p0[8]; struct MG* k20; char p1[20]; struct K44* k44; u32 k48; struct K52* k52; char p2[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; char p3[16]; struct K112* k112; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; u32 k140; struct K144* k144; char p6[28]; struct K176* k176; char p5[8]; struct K188* k188; char p7[16]; struct K208* k208; char p8[36]; struct K248* k248; }; extern GG* g_014fae3c;
struct T1 { char p[36]; void* k36; u32 k40; char p0[28]; void* k72; char p1[52]; void* k128; char p2[128]; void* k260; void* k264; void* k268; void* k272; void* k276; char p3[40]; void* k320; }; struct T3 { char p[8]; T1* k8; }; struct TX { const char* p; }; extern u32 g_01352830;
struct AG { u32 a, b; };
extern "C" int fn_0003f9e4(AG*);
extern "C" float fn_0003fa18(AG*);
extern "C" const char* fn_0003faac(AG*);
extern "C" int fn_0003fab4(AG*, int);
struct U; extern U* g_01557000; struct K;
extern "C" int fn_00412aa4(U*);
extern "C" u8 fn_000fa5b0(NW*);
extern "C" int fn_00111070(NW*);
extern "C" K* fn_0040b90c(void*);
extern "C" int fn_002e36cc(W0*, int, int, int);
extern "C" int fn_0040f110(K*, const char*, const char*);
extern "C" u8 fn_002e3990(W0*);
extern "C" int fn_003f9ff8(void*, int);
extern "C" int fn_00400b40(void*, int, int);
extern "C" int fn_0033e2c8(AG* a) { const char* s = fn_0003faac(a++); const char* z = fn_0003faac(a); NW* n = g_014a54b8->k128; if (g_01557000) fn_00412aa4(g_01557000); if (fn_000fa5b0(n)) { fn_00111070(n); return 1; } T1* w = g_014a54b8->k108->k8; K* q = fn_0040b90c(w->k260); W0* d = g_014fae3c->k0; if (d->fl()) { fn_002e36cc(d, 343, 0, 0); fn_0040f110(q, "g01", "qd1002"); } else { fn_002e36cc(d, 322, 0, 0); if (!fn_002e3990(d)) fn_0040f110(q, s, z); else fn_0040f110(q, "d01", "qd1001"); } void* m = w->k272; fn_003f9ff8(m, 0); fn_00400b40(m, 0, 0); if (g_014fae3c->k84) g_014fae3c->k84->b4725 = 0; return 1; }
