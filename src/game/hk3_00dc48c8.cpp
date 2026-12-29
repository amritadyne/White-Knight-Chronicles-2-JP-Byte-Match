// Reference for the shape of this function: github.com/momusdigital/fnv_decomp (Havok, hkpMultiSphereAgent)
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
struct HV { V4 v; };
struct HTf { HV c0, c1, c2, t; HTf() {} HV& col(int i) { return (&c0)[i]; } const HV& col(int i) const { return (&c0)[i]; } HTf(const HTf& o) { HV* d = &c0; const HV* s = &o.c0; HV x = s[0], y = s[1], z = s[2], w = s[3]; d[0] = x; d[1] = y; d[2] = z; d[3] = w; } };
struct HSw { HV c0, c1, r0, r1, com; };
struct HMs { HTf tf; HSw sw; HV da; float r, ld, ad; u8 a, b, c; };
template <class T> struct Ax : AB { T* d; int n; int c;
  Ax() : d(0), n(0), c(0x80000000) {} ~Ax() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  Ax(T* p, int m, int k) : d(p), n(m), c(0x80000000 | k) {} void rv2(int k) { if (cap() < k) { int c2 = 2 * cap(); rs(k < c2 ? c2 : k, sizeof(T)); } } void rv3(int k) { const int o = cap(); if (k > o) { int c2 = 2 * o; rs(c2 > k ? c2 : k, sizeof(T)); } } void rv4(const int& k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } } T& eu() { return d[n++]; } T& eu2() { T& r = d[n]; n++; return r; } int cap() const { return c & 0x3fffffff; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } } };
template <class T, int N> struct Ai : Ax<T> { T st[N]; Ai() : Ax<T>(st, 0, N) {} };
struct Ct { virtual ~Ct(); virtual int num() const; virtual u32 first() const; virtual u32 next(u32 k) const; virtual int s5(); virtual const struct Sh* get(u32 k, void* buf) const; };
struct Sh : RO { int m_8; int m_12; virtual void s4(); virtual const Ct* cont() const; };
struct HMs; struct Cb { const Sh* m_0; u32 m_4; const HMs* m_8; const Cb* m_12; Cb(const Cb* p, const HMs* m) { m_12 = p; m_8 = m; } void ss(const Sh* s, u32 k) { m_0 = s; m_4 = k; } };
struct Fi { virtual ~Fi(); virtual void s2(); virtual void s3(); virtual void s4(); virtual hkBool en(const struct In& i, const Cb& a, const Cb& b, const Ct& c, u32 k) const; };
struct Ag : RO { void* m_8; Ag(void* m) : m_8(m) {} virtual ~Ag() {} virtual void a4(); };
struct Ds { typedef Ag* (*CF)(const Cb& a, const Cb& b, const In& i, void* m); struct R { CF f; int x[4]; }; char p[416]; u8 t0[32][32]; u8 t1[32][32]; R r[64]; 
  int ix(int a, int b, int s) const { return s ? t1[a][b] : t0[a][b]; } CF cf(int a, int b, int s) const { return r[ix(a, b, s)].f; } };
struct In { Ds* m_0; char p[44]; const Fi* m_48; char q[28]; int m_80; };
struct Pr { u32 m_0; Ag* m_4; };
struct Oa : Ag { Ai<Pr, 4> m_12; Oa(const Cb& a, const Cb& b, const In& i, void* m); virtual ~Oa(); void* operator new(__SIZE_TYPE__ n) { Oa* b = (Oa*)TM->al(n, 32); b->m_mem = (u16)n; return b; } void operator delete(void* p) { TM->de(p, 56, 32); } };

struct HS : Sh { virtual ~HS() {} };
struct HSr : HS { virtual ~HSr() {} };
struct HCx : HSr { virtual ~HCx() {} };
struct HSp : HCx { float radius; u32 pad[3]; HSp(float r) __asm__("fn_00d93058"); virtual ~HSp() {} };
struct HMu : HS { const HV* gs() const { return s; } const HV& gi(int i) const { return s[i]; } float rad(int i) const { return ((const float*)&s[i])[3]; } int gn() const { return n; } int n; int z[3]; HV s[8]; };
static inline void tps(HV& o, const HTf& m, const HV& t, const HV& p) { V4 x = vec_splat(p.v, 0), y = vec_splat(p.v, 1), z = vec_splat(p.v, 2); V4 zz = (V4){0.0f, 0.0f, 0.0f, 0.0f}; x = vec_madd(x, m.col(0).v, zz); y = vec_madd(y, m.col(1).v, x); z = vec_madd(z, m.col(2).v, y); o.v = vec_add(t.v, z); }
static inline void sp3(HMs& ms, const HMs& o, const HV& p) { V4 x = vec_splat(p.v, 0), y = vec_splat(p.v, 1), z = vec_splat(p.v, 2); V4 zz = (V4){0.0f, 0.0f, 0.0f, 0.0f}; x = vec_madd(x, ms.tf.col(0).v, zz); y = vec_madd(y, ms.tf.col(1).v, x); z = vec_madd(z, ms.tf.col(2).v, y); ms.tf.t.v = vec_add(o.tf.t.v, z); ms.sw.c0.v = vec_add(o.sw.c0.v, z); ms.sw.c1.v = vec_add(o.sw.c1.v, z); }
static inline Ag* n1(const Ds& d, const Cb& a, const Cb& b, const In& i, void* m) { return d.cf(a.m_0->m_12, b.m_0->m_12, i.m_80)(a, b, i, m); }
static inline Ag* n2(const Cb& a, const Cb& b, const In& i, void* m) { return i.m_0->cf(a.m_0->m_12, b.m_0->m_12, i.m_80)(a, b, i, m); }
static inline Ag* n3(const Cb& a, const Cb& b, const In& i, void* m) { const int x = a.m_0->m_12; const int y = b.m_0->m_12; const Ds* d = i.m_0; int t; if (i.m_80) t = d->t1[x][y]; else t = d->t0[x][y]; return d->r[t].f(a, b, i, m); }
static inline Ag* n4(const Cb& a, const Cb& b, const In& i, void* m) { Ds::CF f = i.m_0->cf(a.m_0->m_12, b.m_0->m_12, i.m_80); return f(a, b, i, m); }
static inline Ag* n5(void* m, const In& i, const Cb& b, const Cb& a) { return i.m_0->cf(a.m_0->m_12, b.m_0->m_12, i.m_80)(a, b, i, m); }
static inline Ag* n6(const Cb* a, const Cb* b, const In* i, void* m) { return i->m_0->cf(a->m_0->m_12, b->m_0->m_12, i->m_80)(*a, *b, *i, m); }
template <class A> static inline void rvs(A& a, int k) { a.rv(k); }
inline Oa::Oa(const Cb& a, const Cb& b, const In& i, void* m) : Ag(m) { const HMu* s = static_cast<const HMu*>(a.m_0); const int nn = s->n; m_12.rv(nn);  HSp sh(0.0f); HMs ms(*a.m_8); Cb w(&a, &ms); for (int k = 0; k < nn; k++) { const HV& p = ((const HV*)((const char*)s + 32))[k]; sp3(ms, *a.m_8, p); sh.radius = ((const float*)&p)[3]; w.ss(&sh, k); Pr& e = m_12.eu(); Ag* g = i.m_0->cf(w.m_0->m_12, b.m_0->m_12, i.m_80)(w, b, i, m); e.m_4 = g; e.m_0 = k;  } } struct Ob : Oa { Ob(const Cb& a, const Cb& b, const In& i, void* m) : Oa(b, a, i, m) {} virtual ~Ob(); }; struct Oc : Ob { Oc(const Cb& a, const Cb& b, const In& i, void* m) : Ob(a, b, i, m) {} virtual ~Oc(); }; Ag* cr(const Cb& a, const Cb& b, const In& i, void* m) { return new Oc(a, b, i, m); }
// as ._Z2crRK2CbS1_RK2InPv 00dc48c8
