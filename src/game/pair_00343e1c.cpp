#include "wkc2.h"
struct NW; struct W1 { char p0[72]; struct N72* k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; struct K8* k8; char p0[8]; struct MG* k20; char p1[8]; struct K32* k32; char p2[8]; struct K44* k44; u32 k48; struct K52* k52; char p3[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; struct K96* k96; struct K100* k100; struct K104* k104; u32 k108; struct K112* k112; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; struct K140* k140; struct K144* k144; struct K148* k148; char p6[8]; struct K160* k160; char p7[12]; struct K176* k176; char p5[8]; struct K188* k188; struct K192* k192; struct K196* k196; char p8[8]; struct K208* k208; u32 k212; struct K216* k216; char p9[28]; struct K248* k248; }; extern GG* g_014fae3c;
struct T1 { char p[36]; void* k36; u32 k40; char p0[24]; void* k68; void* k72; void* k76; char p1[48]; void* k128; char p2[128]; void* k260; void* k264; void* k268; void* k272; void* k276; char p3[4]; void* k284; char p4[8]; void* k296; char p5[20]; void* k320; }; struct T3 { char p[8]; T1* k8; }; struct TX { const char* p; }; extern u32 g_01352830;
typedef __vector float VF; struct K; struct D; extern u32 g_0135b018, g_0135b00c;
struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20(); virtual void v21(); virtual void v22(); virtual void v23(); virtual void v24(); virtual void v25(); virtual void v26(); virtual void v27(); virtual u8 v28();  };
extern "C" void fn_00402b64(void*, int, int, int, int);
extern "C" O* fn_003fc9f8(void*, u32);
extern "C" D* fn_00bc3e60(O*, void*, void*, int);
extern "C" void fn_00397400(D*, int, int);
extern "C" void fn_00416d78(void*, int);
extern "C" K* fn_0040b90c(void*);
extern "C" void fn_0040f110(K*, const char*, const char*);
extern "C" void fn_0040bc60(void*, float, VF);
static inline VF zv() { VF v = { 0, 0, 0, 0 }; return v; }
extern "C" int fn_00343e1c() { T1* w = g_014a54b8->k108->k8; void* m = w->k272; void* k = w->k260; void* p = w->k296; fn_00402b64(m, 0, 3, 1, 0); O* o = fn_003fc9f8(m, 24250 << 16 | 35154); if (o && o->v28()) { D* d = fn_00bc3e60(o, &g_0135b018, &g_0135b00c, 0); if (d) { fn_00397400(d, 1, 1); fn_00416d78(p, 10); } } K* q = fn_0040b90c(k); fn_0040f110(q, "f25", "qm12999"); fn_0040bc60(k, 0.0f, (VF){ 0, 0, 0, 0 }); return 1; }
