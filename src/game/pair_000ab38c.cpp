#include "wkc2.h"

extern "C" { void* fn_00bc3b50(void* mem, int n, int cls); void fn_00bc3c50(void* mem, void* p, int n, int cls); } struct tlsr { void* f_0; }; extern __thread tlsr tls_00bdd1b0_0;
extern "C" { extern void* g_01368068[]; extern void* g_013562e8[]; extern void* g_01355ea0[]; extern char g_015790c0[]; void fn_00bc3c80(void*); void* fn_00bc40b0(void*); void em(void*); }
struct Bo { char b; ~Bo() {} }; struct T0 {}; struct HB { u8 b; }; struct SS; extern "C" HB fn_00bc4090(SS*);
struct SS { u32 p[4]; SS(u32 a) __asm__("fn_00bc4080"); ~SS() __asm__("fn_00bc4110"); bool ok() { return fn_00bc4090(this).b; } };  

static inline void* mem() { return tls_00bdd1b0_0.f_0; } struct Hkh { int v; u16 sz; };
struct PK { void* operator new(__SIZE_TYPE__ n) { Hkh* h = (Hkh*)fn_00bc3b50(tls_00bdd1b0_0.f_0, n, 6); h->sz = n; return h; } void operator delete(void* p) { fn_00bc3c50(tls_00bdd1b0_0.f_0, p, ((Hkh*)p)->sz, 6); } PK() __asm__("fn_00bc40a0"); virtual ~PK(); virtual void v2(); virtual void v3(); virtual void v4(void*); virtual void v5(); virtual void* v6(void*); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void* v13(); char q[124]; };
struct R00 { virtual ~R00() {} virtual void k(); }; struct R0 : R00 { u16 sz; u16 rc; R0() : rc(1) {} virtual ~R0(); virtual void k(); }; inline R0::~R0() {}
enum EN { EN0, EN1 }; struct W1 { u32 v; W1(int n) { v = n; } }; struct W2 { void* v; W2(int n) { v = (void*)n; } }; union U1 { u32 v; float f; U1(int n) { v = n; } }; struct W3 { u32 v; W3(int n) : v(n) {} }; struct W4 { void* v; W4(int n) : v((void*)n) {} ~W4() {} }; struct W5 { u16* v; W5(int n) : v((u16*)n) {} }; struct W6 { u32 v; W6(int n) { set(n); } void set(u32 x) { v = x; } }; struct W7 { u8 v[4]; W7(int n) { *(u32*)v = n; } }; typedef u32 __attribute__((may_alias)) ua;

typedef __vector float vf4;
struct V { vf4 v; V() {} V& operator=(const V& o) { v = o.v; return *this; } V(float x, float y, float z, float w) { union { float f[4]; vf4 v; } t; t.f[0] = x; t.f[1] = y; t.f[2] = z; t.f[3] = w; v = t.v; } void zero() { v = (vf4){0,0,0,0}; } void add(const V& o) { float* p = (float*)this; const float* q = (const float*)&o; p[0] += q[0]; p[1] += q[1]; p[2] += q[2]; } };
extern "C" { extern char g_0157da50[]; void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3a40(void*); void fn_00bc3cf0(void*, int); struct RB; void fn_00bc4070(RB*, V*); void fn_00bc3fb0(RB*); void fn_00bc3fc0(RB*, int, int, int); }
struct TF { V a, b, c, d; void operator=(const TF& o) { float* p = (float*)this; const float* q = (const float*)&o; *(vf4*)p = *(vf4*)q; *(vf4*)(p + 4) = *(vf4*)(q + 4); *(vf4*)(p + 8) = *(vf4*)(q + 8); *(vf4*)(p + 12) = *(vf4*)(q + 12); } };
struct HQ { u16* d; int n; int c; HQ() : d(0), n(0), c(0x80000000) {} ~HQ() { if (c >= 0) fn_00bc3c50(tls_00bdd1b0_0.f_0, d, (c & 0x3fffffff) * 2, 24); } };
template <class T> struct AR { T* d; int n; int c; AR() : d(0), n(0), c(0x80000000) {} int size() const { return n; } T& at(int i) { return d[i]; } ~AR() { if (c >= 0) fn_00bc3c50(tls_00bdd1b0_0.f_0, d, (c & 0x3fffffff) * sizeof(T), 24); } void push(const T& t) { if (n == (c & 0x3fffffff)) fn_00bc3cf0(this, sizeof(T)); d[n++] = t; } };
struct MO { virtual void m0(); virtual void m1(); virtual void m2(); virtual void m3(); virtual void m4(); virtual void m5(); virtual void m6(); virtual void m7(); virtual void m8(); virtual void m9(); virtual void m10(); virtual void m11(); virtual void m12(); virtual void m13(); virtual void m14(); virtual void m15(); virtual void m16(); virtual void m17(V*); };
static inline u32 cf(int l, int g) { return l | (g << 16); } static inline u32 cg(int l, int g) { return (g << 16) | l; } static inline u32 cu(u32 l, u32 g) { return l | (g << 16); } static inline u32 ch(u32 l, u32 g) { return (g << 16) | l; }
struct RB { void sf(u32 f) { k44 = f; } char q0[42]; u8 b42; char q1[1]; u32 k44; char q2[44]; float f92; char q3[128]; MO m; char q4[12]; TF t; MO* mo() { return &m; } inline void setv(const V& z) { fn_00bc3fb0(this); mo()->m17((V*)&z); } TF& gt() { return t; } V& gp() { return *(V*)&t.d; } };
struct SY { char q0[8]; RB** d; int n; };
struct PD { char q0[12]; AR<SY*> a; int gn() { return a.n; } SY* gs(int i) { return a.d[i]; } AR<SY*>& ga() { return a; } };
extern "C" PD* fn_00bc40c0(void*, void*, int);
struct D_000ab38c : R0 { void* k8; PD* k12; bool b16; int k20; bool b24; V k32; AR<TF> a; AR<u16> b; D_000ab38c(u32, V* pos, int l, int g); virtual ~D_000ab38c(); virtual void k(); };
D_000ab38c::D_000ab38c(u32 pa, V* pos, int l, int g) : k8(0), k12(0), b16(0), k20(0), b24(0) { k32.zero(); SS s(pa); if (s.ok()) { PK* o = new PK; o->v4((void*)s.p[2]); k8 = o->v13(); fn_00bc3c80(k8); PD* pd = fn_00bc40c0(o->v6(fn_00bc40b0(g_015790c0)), fn_00bc40b0(g_0157da50), 0); k12 = pd; k32 = *pos; if (pd) { const AR<SY*>& ar = pd->ga(); fn_00bc3a20(fn_00096b70());
for (int i = 0; i < ar.size(); i++) { SY* x = ar.d[i]; if (l >= 0) for (int j = 0; j < x->n; j++) { RB* r = x->d[j]; r->k44 = g << 16; r->k44 |= l; V v(r->gp()); a.push(r->gt()); v.add(*pos); fn_00bc4070(x->d[j], &v); { V z(0, 0, 0, 0); RB* r = x->d[j]; fn_00bc3fb0(r); MO* mo = (MO*)((char*)r + 224); mo->m17(&z); } fn_00bc3fc0(x->d[j], 5, 1, 0); x->d[j]->b42 = 0; k20++; x->d[j]->f92 = 10.0f; } }
fn_00bc3a40(fn_00096b70()); } delete o; } }
