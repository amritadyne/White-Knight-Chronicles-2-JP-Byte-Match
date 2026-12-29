#include "wkc2.h"
template<int N> struct It { u32 d[N]; u32 key; u16 w, idx; };
template<class T> struct Tb { u16 hd, k2, n, z6; u32 z8; T** d; u32 off; u32 z20[3];
 T* at(u32 i) const { return i ? *d + (i - 1) : 0; }
 T* fst() const { return at(hd); }
 u16* ix() const { return (u16*)((char*)*d + off); }
 T* idx(u32 i) const { return at(ix()[i]); }
 u32 fi(u32 k) const { u32 c = n; if (c) { const u16* x = ix(); T* b = *d; u32 lo = 0; u32 hi = c - 1; while (lo <= hi) { int m = lo + ((hi - lo) >> 1); T* e = (x[m] ? b + (x[m] - 1) : 0); if (k == e->key) { int j = m; for (; j > 0; j--) { T* p = (x[j - 1] ? b + (x[j - 1] - 1) : 0); if (k != p->key) break; } return j; } if (k < e->key) { if (m <= 0) break; hi = m - 1; } else lo = m + 1; } } return 0xffff; }
 T* find(u32 k) const { if (at(hd)) { u32 i = fi(k); if (i < n) return idx(i); } return 0; }
 T* next(T* e) const { T* p = 0; u32 i = e->idx; if ((u32)n - 1 > i) { const u16* x = ix() + i; p = at(x[1]); if (p->key != e->key) return 0; } return p; } };
union V4 { __vector float v; float f[4]; V4() {} V4(float x, float y, float z) { f[0] = x; f[1] = y; f[2] = z; } void add(const V4& o) { v = vec_add(v, o.v); } void set(float x, float y, float z) { float* q = (float*)this; q[0] = x; q[1] = y; q[2] = z; } };
struct AG { u32 a, b; }; struct TT; extern TT g_011aff30; struct TI; extern TI g_0135d008, g_0135cd90, g_0135d0b0;
extern "C" { const char* fn_0003faac(AG*); int fn_0003f9e4(AG*); float fn_0003fa18(AG*); u32 fn_000769b4(TT*, const char*, int, int, int, int); void* fn_00bc3e60(void*, TI*, TI*, int); }
static inline u32 hs(const char* s) { return fn_000769b4(&g_011aff30, s, 0, -1, 0, 0); }
struct O {  }; struct E { O* p; u32 key; u16 w, idx; };
struct S0 { u32 z[2]; void* k8; char p[516]; Tb<E> t528; char q[160]; Tb<E> t720; Tb<E> t752; Tb<E> t784; }; struct K8 { u32 k0, k4; char p[100]; u8 k108; float k112, k116, k120; V4 pz() const { V4 r; r.set(k112, k116, k120); return r; } void of(V4& v) const { if (k108) { V4 w; w.set(k112, k116, k120); v.v = vec_add(v.v, w.v); } }  V4 ps() const { V4 r; r.set(k112, k116, k120); return r; }  };
struct G4 { S0* k0; u32 k4; K8* k8; }; extern G4 g_014fd470; struct GG { void* k0; void* k4; u32 z[3]; void* k20; u32 z2[38]; void* k176; void* k180; }; struct TG { GG* g; }; extern TG g_014fae3c;
static inline O* nm(Tb<E>& t, const char* s) { E* e = t.find(hs(s)); return e ? e->p : 0; }
struct C { u32 a; };
static inline C* cs(O* p) { return p ? (C*)fn_00bc3e60(p, &g_0135d008, &g_0135cd90, 0) : 0; }
struct R { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void vv(V4*, float); char p[308]; float k312; }; extern "C" { R* fn_0051387c(C*); }
extern "C" int fn_004f901c(AG* a) { const char* s = fn_0003faac(a++); float x = fn_0003fa18(a++); float y = fn_0003fa18(a++); float z = fn_0003fa18(a); C* c = cs(nm(g_014fd470.k0->t528, s)); if (!c) return 0; V4 w, v; u8 o = g_014fd470.k8->k108; v.set(x, y, z); if (o) { K8* k = g_014fd470.k8; w.set(k->k112, k->k116, k->k120); v.v = vec_add(v.v, w.v); } R* r = fn_0051387c(c); if (r) r->vv(&v, r->k312); return 1; }
