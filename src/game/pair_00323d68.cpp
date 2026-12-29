#include "wkc2.h"
template<int N> struct It { u32 d[N]; u32 key; u16 w, idx; };
template<class T> struct Tb { u16 hd, k2, n, z6; u32 z8; T** d; u32 off; u32 z20[8];
 T* at(u32 i) const { return i ? *d + (i - 1) : 0; }
 T* fst() const { return at(hd); }
 u16* ix() const { return (u16*)((char*)*d + off); }
 T* idx(u32 i) const { return at(ix()[i]); }
 u32 fi(u32 k) const { u32 c = n; if (c) { const u16* x = ix(); T* b = *d; u32 lo = 0; u32 hi = c - 1; while (lo <= hi) { int m = lo + ((hi - lo) >> 1); T* e = (x[m] ? b + (x[m] - 1) : 0); if (k == e->key) { int j = m; for (; j > 0; j--) { T* p = (x[j - 1] ? b + (x[j - 1] - 1) : 0); if (k != p->key) break; } return j; } if (k < e->key) { if (m <= 0) break; hi = m - 1; } else lo = m + 1; } } return 0xffff; }
 T* find(u32 k) const { if (at(hd)) { u32 i = fi(k); if (i < n) return idx(i); } return 0; }
 T* next(T* e) const { T* p = 0; u32 i = e->idx; if ((u32)n - 1 > i) { const u16* x = ix() + i; p = at(x[1]); if (p->key != e->key) return 0; } return p; } };
struct NW; struct W1 { char p0[72]; u32 k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; char p0[12]; struct MG* k20; char p1[20]; struct K44* k44; u32 k48; struct K52* k52; char p2[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; char p3[20]; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; u32 k140; struct K144* k144; char p6[28]; struct K176* k176; char p5[8]; struct K188* k188; char p7[16]; struct K208* k208; char p8[36]; struct K248* k248; }; extern GG* g_014fae3c;
struct E { u32 k0; char p[53]; u8 b57; char q[26]; u16 nx; u16 z; }; struct T { u16 hd, k2, n, z6; u32 z8; E** d; E* at(u16 i) { return i ? &(*d)[i - 1] : 0; } }; struct S { char p[20]; T l; };
extern "C" void fn_00170c90(HH*, E*);
extern "C" void fn_0016d5b8(HH*, u32*);
extern "C" u32* fn_001683f4(HH*, u32, u32);
extern "C" int fn_00323d68(S* s, u8 k, u8 f) { HH* h = g_014fae3c->k4; T* l = &s->l; for (E* e = l->at(l->hd); e; ) { E* x = l->at(e->nx); if (e->b57 == k) { fn_00170c90(h, e); if (f) { for (int i = 0; u32* o = fn_001683f4(h, e->k0, i); i++) fn_0016d5b8(h, o); } } e = x; } return 1; }
