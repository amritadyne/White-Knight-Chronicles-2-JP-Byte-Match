#include "wkc2.h"
struct NW; struct W1 { char p0[72]; u32 k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; struct K8* k8; char p0[8]; struct MG* k20; char p1[20]; struct K44* k44; u32 k48; struct K52* k52; char p2[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; char p3[16]; struct K112* k112; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; u32 k140; struct K144* k144; char p6[28]; struct K176* k176; char p5[8]; struct K188* k188; char p7[16]; struct K208* k208; char p8[36]; struct K248* k248; }; extern GG* g_014fae3c;
struct AG { u32 a, b; };
extern "C" int fn_0003f9e4(AG*);
extern "C" float fn_0003fa18(AG*);
extern "C" const char* fn_0003faac(AG*);
extern "C" int fn_0003fab4(AG*, int);
struct E { char p[220]; u32 k220; u32 z[2]; };
extern "C" void fn_002aeec8(K8*, E**, u32*);
extern "C" u32 fn_0054c5a0(u32, u8, u8, u32*);
extern "C" void fn_0054c680(u32, u32, u16*, u16*);
extern "C" void fn_0055055c(u16, u16, bool);
extern "C" int fn_0033ef64(AG* a, int n) { if (n <= 2) return -1; int id = fn_0003f9e4(a++); int x = fn_0003f9e4(a++); int y = fn_0003f9e4(a++); bool f = false; if (n != 3) f = fn_0003f9e4(a) != 0; E* e; u32 c; u16 p, q; u32 h; fn_002aeec8(g_014fae3c->k8, &e, &c); u32 i; { E* z = e; for (i = 0; (u32)i < c; i++, z++) if (z->k220 == id) goto f; } return -1; f: h = 0; u32 r = fn_0054c5a0(i, x, y, &h); q = 0; p = 0; fn_0054c680(r, h, &q, &p); fn_0055055c(q, p, f); return 1; }
