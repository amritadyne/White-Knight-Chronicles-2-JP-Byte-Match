#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct TM_ { void* al(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct BO { BO() {} virtual ~BO() {} virtual void fv(); };
struct RO : BO { u16 m_mem; s16 m_ref; RO() : m_ref(1) {} virtual ~RO() {} virtual void cs(void*, const void*) const;
  void* operator new(__SIZE_TYPE__ n) { RO* b = static_cast<RO*>(TM->al(n, 27)); b->m_mem = (u16)n; return b; }
  void operator delete(void* p) { RO* b = static_cast<RO*>(p); TM->de(p, b->m_mem, 27); }
  void addr() const __asm__("fn_00c91ca4"); void remr() const __asm__("fn_00c922e8"); };
struct AB { void rm(int s) __asm__("fn_00c86620"); void rs(int n, int s) __asm__("fn_00c86700"); };
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }
  void ss(int k) { rv(k); n = k; }
  void pz(const T& t) { if (n == cap()) rm(sizeof(T)); int k = n; d[k] = t; n = k + 1; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };
typedef vector unsigned int U4; typedef vector unsigned char B4; typedef vector int I4;
static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; }
static inline B4 pa_() { const B4 z = {4,5,6,7,8,9,10,11,0,1,2,3,12,13,14,15}; return z; } static inline B4 pb_() { const B4 z = {8,9,10,11,0,1,2,3,4,5,6,7,12,13,14,15}; return z; } static inline U4 sg_() { const U4 z = {0x80000000,0x80000000,0x80000000,0x80000000}; return z; }
#define pa pa_()
#define pb pb_()
#define sg sg_()
 struct Tb { U4 v[16]; }; extern const Tb mk_;
#define mk mk_.v
 static inline V4 kh_() { const V4 z = {-0.5f,-0.5f,-0.5f,-0.5f}; return z; }
#define kh kh_()
static inline U4 kw_() { const U4 z = {0,0,0,0xffffffff}; return z; }
#define kw kw_()

struct W; union UF { V4 q; float f[4]; int i[4]; };
static inline float fst(V4 e) { UF u; u.q = e; return u.f[0]; }
static inline V4 sp(float f) { UF u; u.f[0] = f; return vec_splat(u.q, 0); }
static inline V4 hsum(V4 d) { V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(d, d, 4)); }
struct W { V4 q; W() {} W(const W& o) : q(o.q) {} W& operator=(const W& o) { q = o.q; return *this; }
 inline void setf(float x, float y, float z, float w = 0.0f) { UF u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.i[3] = 0; q = u.q; } inline void zero() { q = ZERO(); } inline void sub(const W& a, const W& b) { q = vec_sub(a.q, b.q); } inline void add(const W& a, const W& b) { q = vec_add(a.q, b.q); }
 inline void mul4(const W& a, const W& b) { q = vec_madd(a.q, b.q, ZERO()); } inline void mul(const W& a, float f) { q = vec_madd(a.q, sp(f), ZERO()); }
 inline void crs(const W& a, const W& b) { const V4 X = vec_madd(vec_perm(a.q, a.q, pa), vec_perm(b.q, b.q, pb), ZERO()); q = vec_nmsub(vec_perm(a.q, a.q, pb), vec_perm(b.q, b.q, pa), X); }
 inline float dot3(const W& b) const { return fst(hsum(vec_madd(q, b.q, ZERO()))); } inline float len2() const { return dot3(*this); } inline float& at(int i) { return ((float*)&q)[i]; } inline const float& at(int i) const { return ((const float*)&q)[i]; }
 inline bool eq3(const W& b, float t) const { const V4 d = vec_andc(vec_sub(q, b.q), (V4)sg); U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[14], m); return vec_all_eq(m, (U4)vec_splat_s32(-1)); } };
struct SR { V4 v; SR() {} SR(V4 q) : v(q) {} SR(const SR& o) : v(o.v) {} inline float get() const { return fst(v); } };
static inline V4 one_() { const V4 z = {1.0f,1.0f,1.0f,1.0f}; return z; }
extern const float hf_[4] __asm__("lbl_0120e230"); static inline V4 half_() { return *(const V4*)hf_; }
static inline V4 inv_(V4 d) { const V4 i = vec_re(d); return vec_madd(vec_nmsub(i, d, one_()), i, i); }
static inline V4 hd(const W& a, const W& b) { return hsum(vec_madd(a.q, b.q, ZERO())); }
static inline void muls(W& o, const W& a, V4 k) { o.q = vec_madd(a.q, k, ZERO()); }
static inline V4 isq(V4 l) { const V4 r = vec_rsqrte(l); const V4 rr = vec_madd(r, r, ZERO()); const V4 h = vec_madd(r, half_(), ZERO()); return vec_sel(vec_madd(vec_nmsub(l, rr, one_()), h, r), ZERO(), vec_cmpeq(ZERO(), l)); }
struct M3 { W a, b, c; inline W& col(int i) { return (&a)[i]; } inline const W& col(int i) const { return (&a)[i]; } };
struct Tf4 { W c0, c1, c2, c3; inline W& col(int i) { return (&c0)[i]; } inline const W& col(int i) const { return (&c0)[i]; } };
struct Aa { W a, b; inline void ce(W& r) const { r.q = vec_madd(half_(), vec_add(a.q, b.q), ZERO()); } inline void ha(W& r) const { r.q = vec_madd(half_(), vec_sub(b.q, a.q), ZERO()); } };
static inline void abs_(W& o, const W& a) { o.q = vec_andc(a.q, (V4)sg); }
static inline void setall(W& o, float f) { o.q = sp(f); }
static inline void tp(W& o, const Tf4& t, const W& v) { V4 r = vec_madd(vec_splat(v.q, 0), t.col(0).q, t.col(3).q); r = vec_madd(vec_splat(v.q, 1), t.col(1).q, r); r = vec_madd(vec_splat(v.q, 2), t.col(2).q, r); o.q = r; }
static inline W zv() { W z; z.zero(); return z; }
struct MMt; struct TLt { MMt* f_0; }; extern __thread TLt tls_00bdd1b0_0; extern "C" int fn_00c8f930(MMt*, void*, int, int);
struct Kc { const char* m_0; }; struct Pr { void* m_0; const Kc* m_4; }; struct Pq { const Kc* m_0; void* m_4; };
extern "C" u32 fn_00c86620(u32, long); extern "C" void fn_00c86700(u32, int, long); struct Aq { Pq* d; int n; int rmx(int s) __asm__("fn_00c86620"); Aq() : d(0), n(0), c(0x80000000) { } ~Aq() { if (c >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (c & 0x3fffffff) * 8, 24); } int sz() const { return n; } void rv(int k) { if ((c & 0x3fffffff) < k) fn_00c86700((long)this, k, 8); } void rw(int k) { int o = c & 0x3fffffff; if (o < (long)k) fn_00c86700((u32)this, k, 8); } void rsx(int k, int s) __asm__("fn_00c86700"); int c; u32 pp(const Pq& t) { if (n == (c & 0x3fffffff)) fn_00c86620((u32)this, 8); Pq* const a = d; Pq& e = a[n]; n = n + 1; e = t; } u32 sw(Aq& o) { Pq* const a = d; d = o.d; const u32 b = n; o.d = a; const int e = c; n = o.n; o.n = b; c = o.c; o.c = e; } };
struct Mp { int m_4; u32 m_0; u64 gt(u64 k, u64 df) __asm__("fn_00cb88d8"); int m_8; int ok(int i) const { return m_8 >= i; } bool ha(u64 k) { { __typeof__(ok(fk((u32)k))) r_ = ok(fk(k)); return r_; } } void in(u64 k, u64 v) __asm__("fn_00cb92e4"); u32 fk(u64 k) const __asm__("fn_00cb8954"); };
struct Rg { virtual void a3(); virtual void a2(); virtual int a4(); virtual u32 a0(); virtual void a5(); virtual void a1(); virtual void a6(const char* n, const Kc* k); int y[9]; Mp m_40; }; struct Fa { virtual int a2(); virtual int a0(); virtual void a4(); virtual void a1(); virtual int a3(); virtual void* a5(const char* n); };
int ds(void* o, int a, u32 b, u32 c) __asm__("fn_00cda30c"); hkBool hv(void* o) __asm__("fn_00c931ac");
struct Vr { u32 x; Rg* m_4; int f(u64 a, u32 b, Aq& o) __asm__("xg"); Fa* m_8; int m_12; int m_16, m_20; Mp m_24; };
int Vr::f(u64 a, u32 b, Aq& o) { m_24.in(a, 2); Aq nw; { const u32 t0 = o.n; if (0 < (int)t0) nw.rsx((long)t0, 8); } for (int i = 0; i < ({ __typeof__(o.sz()) y_ = o.sz(); y_; }); i++) { Pq& p = o.d[i]; const Kc* const k = p.m_0; const char* const nm = k->m_0; m_4->a6(nm, k); if (nm && !m_24.ha((u64)nm)) { m_24.in((u64)nm, 1); const char* const n2 = p.m_0->m_0; ds(p.m_4, m_12, m_16, m_20); if (hv(p.m_4)) { const char* const q = (const char*)m_4->m_40.gt((u64)n2, 0); p.m_4 = m_8->a5(q); ds(p.m_4, m_12, m_16, (int)m_20); } nw.pp(p); } } o.sw(nw); return 0; }
// as .xg 00cdd130
