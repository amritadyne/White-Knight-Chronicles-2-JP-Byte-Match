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
struct MSt { int z[4]; int m_16; int y[7]; int m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline int tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3 { const char* n; u32 t; int w; }; static inline u32 tm(const char* n) { MSt* s = tms; const int p = s->m_16; if (s->m_48 > (u32)p) { ((E3*)p)->n = n; ((E3*)p)->t = tb(); s->m_16 = p + 12; } } typedef vector unsigned char Vb; static inline Vb p1_() { const Vb z = {8,9,10,11,20,21,22,23,12,13,14,15,0,0,0,0}; return z; } static inline Vb p2_() { const Vb z = {0,1,2,3,24,25,26,27,4,5,6,7,0,0,0,0}; return z; }
static inline V4 tmu(const M3& t, const W& w) { const V4 v = w.q; const V4 a = t.a.q, b = t.col(1).q, c = t.col(2).q; const V4 h = vec_mergeh(a, c), l = vec_mergel(a, c); const V4 r0 = vec_mergeh(h, b), r1 = vec_perm(h, b, p1_()), r2 = vec_perm(l, b, p2_()); V4 x = vec_madd(vec_splat(v, 0), r0, ZERO()); x = vec_madd(vec_splat(v, 1), r1, x); return vec_madd(vec_splat(v, 2), r2, x); }
struct Ab { W lo, hi; }; struct Ns { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void gb(const Tf4& t, float r, Ab& o) const; }; struct Bm { u32 z[16]; }; struct Cd { const Ns* s; u32 m_4; const M3* m; };
struct In { u32 z[8]; float tol; W pt; int y[27]; }; struct Iz { u32 z[36]; W pt; }; struct Vm { W z[3]; u32 q; Vm() {} }; struct Qe { W p, q, h; const In* in; const Cd* a; const Cd* b; }; extern "C" void fn_00c89c3c(Tf4&, const M3*, const M3*) throw(); extern "C" void fn_00ec3890(Vm&, const Qe&, void*, void*) throw();
static inline void smi(Tf4& t, const M3& x, const M3& y) { fn_00c89c3c(t, &x, &y); } static inline void rmu(W& o, const M3& t, const W& w) { const V4 a = t.a.q, b = t.col(1).q, c = t.col(2).q; const V4 h = vec_mergeh(a, c), l = vec_mergel(a, c); const V4 r0 = vec_mergeh(h, b), r1 = vec_perm(h, b, p1_()), r2 = vec_perm(l, b, p2_()); V4 x = vec_madd(vec_splat(w.q, 0), r0, ZERO()); x = vec_madd(vec_splat(w.q, 1), r1, x); o.q = vec_madd(vec_splat(w.q, 2), r2, x); } static inline V4 s2(UF& u, float f) { u.f[0] = f; return vec_splat(u.q, 0); } static inline int hx(W& h, const Ab& ab, float tol) { h.q = vec_sub(ab.hi.q, ab.lo.q); h.q = vec_add(h.q, sp(tol)); h.q = vec_madd(h.q, sp(0.5f), ZERO()); } static inline int hy(W& o, const Ab& ab, float tol, UF& u1, UF& u2) { const V4 r = s2(u1, tol); const V4 l = ab.lo.q; const V4 k = s2(u2, 0.5f); const V4 g = ab.hi.q; V4 h = vec_sub(g, l); h = vec_madd(h, k, ZERO()); o.q = vec_add(h, r); } static inline u32 ip(W& o, const W& a, const W& b, float t, UF& u) { V4 r = s2(u, t); o.q = vec_madd(r, b.q, vec_madd(vec_sub(one_(), r), a.q, ZERO())); }
extern "C" void xg(const Cd& a, const Cd& b, const In& in, void* c, void* d) __asm__("xg"); void xg(const Cd& a, const Cd& b, const In& in, void* c, void* d) { tm("TtMopp"); { Tf4 t; Qe q; Vm vm; Ab ab; smi(t, *b.m, *a.m); a.s->gb(t, in.tol, ab); rmu(q.q, *b.m, *((const W*)&in + 9)); q.a = &a; q.in = &in; UF u3, u2, u1; hy(q.h, ab, in.tol, u1, u2); ip(q.p, ab.lo, ab.hi, 0.5f, u3); q.q.q = vec_add(q.p.q, q.q.q); q.b = &b; fn_00ec3890(vm, q, c, d); } tm("Et"); }
// as .xg 00dae020
