#include "wkc2.h"
struct NW; struct W1 { char p0[72]; struct N72* k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; union { NW* k128; u8 zu46; }; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; struct K8* k8; char p0[8]; struct MG* k20; char p1[8]; struct K32* k32; char p2[8]; struct K44* k44; u32 k48; struct K52* k52; char p3[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; struct K96* k96; struct K100* k100; struct K104* k104; union { u32 k108; u8 zu45; }; struct K112* k112; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; struct K140* k140; struct K144* k144; struct K148* k148; char p6[8]; struct K160* k160; char p7[12]; struct K176* k176; char p5[8]; struct K188* k188; struct K192* k192; struct K196* k196; char p8[8]; struct K208* k208; u32 k212; struct K216* k216; char p9[28]; struct K248* k248; }; extern GG* g_014fae3c;
struct T1 { char p[36]; void* k36; u32 k40; char p0[24]; void* k68; void* k72; void* k76; char p1[48]; void* k128; char p2[128]; void* k260; void* k264; union { void* k268; u8 zu44; }; union { void* k272; u8 zu43; }; void* k276; char p3[4]; void* k284; char p4[8]; void* k296; char p5[20]; void* k320; }; struct T3 { char p[8]; union { T1* k8; u8 zu42; }; }; struct TX { union { const char* p; u8 zu41; }; }; extern u32 g_01352830;
struct X; struct AG { union { u32 a; u8 zu40; }; union { X* b; u8 zu39; }; };
extern "C" int fn_0003f9e4(AG*);
extern "C" float fn_0003fa18(AG*);
extern "C" const char* fn_0003faac(AG*);
extern "C" int fn_0003fab4(AG*, int);
extern u32 g_011aff30;
extern "C" u32 fn_000769b4(u32*, const char*, int, int, int, int);
static inline u32 hs(const char* s) { return fn_000769b4(&g_011aff30, s, 0, -1, 0, 0); }
static inline u32 id2(AG* a) { if (a->a != 2) return fn_0003f9e4(a); return hs(fn_0003faac(a)); }
static inline u32 id3(AG*& a) { if (a->a == 2) return hs(fn_0003faac(a++)); if (a->a == 0) return fn_0003f9e4(a++); return 0; }
struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual u32 v7(int);  };
struct Y { char p[59]; u8 b59; };
extern "C" static u8 __attribute__((noinline)) stub_00337188(X* p0, AG* p1, int p2) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" O* fn_003a0ea4(void*, u32);
extern "C" int fn_00401fe0(void*, u32);
extern "C" Y* fn_002e59c8(W0*, u32);
extern "C" int fn_00170c90(HH*, Y*);
extern "C" int fn_00170b50(HH*, u32);
extern "C" int fn_002e4b94(W0*, u32, int);
extern "C" int fn_003a6954(void*, O*);
extern "C" int fn_00144394(u32);
extern "C" int fn_00360828(AG* a, int n) { if (stub_00337188(a[-1].b, a, n)) return 1; T1* w = g_014a54b8->k108->k8; void* k = w->k268; void* m = w->k272; u32 h = id2(a); bool f = true; if (n > 1) f = fn_0003f9e4(a + 1) != 0; O* o = fn_003a0ea4(k, h); if (!o) return 0; u32 id = o->v7(3); fn_00401fe0(m, id); W0* z = g_014fae3c->k0; HH* hh = g_014fae3c->k4; Y* y = fn_002e59c8(z, id); if (y) { y->b59 = 1; fn_00170c90(hh, y); } else fn_00170b50(hh, id); fn_002e4b94(z, id, 1); fn_003a6954(k, o); if (f) fn_00144394(h); return 1; }
