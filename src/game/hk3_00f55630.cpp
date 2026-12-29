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
struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3 { const char* n; u32 t; u32 w; }; struct E4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt* s = tms; if (s->m_48 > s->m_16) { E3* e = (E3*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4* e = (E4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } 
static inline void te(const char* n) { MSt* s = tms; if (s->m_48 > s->m_16) { E3* e = (E3*)s->m_16; e->n = n; int v; __asm__ volatile("mftb %0" : "=r"(v)); e->t = v; s->m_16 = (u32)(e + 1); } }
struct Hf; struct Ve; struct SI; struct Ob3 { V4 q[6]; };
struct Tm3 { virtual void* o0(int, int, int); virtual void o1(void*, int, int); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void* oa(int n); virtual void oe(void* p); u32 z[3]; char* cur; u32 z1; char* bs; char* end;
void* as(int n) { char* const r = cur; char* const e = r + n; if (e <= end) { cur = e; return r; } return oa(n); } void ds(void* p) { cur = (char*)p; if (bs == p) oe(p); } };
extern __thread Tm3* TM3 __asm__("hkThreadMemory__s_threadMemoryInstance"); extern "C" void fr3(Tm3* t, void* p, int n, int c) __asm__("fn_01057194"); extern "C" void rs3(void* a, int n, int s) __asm__("fn_010571c4");
template <class T> struct A3 { T* d; int n; int cap; int gs() const { return n; } T& operator[](int i) { return d[i]; } A3() : d(0), n(0), cap(0x80000000) {} ~A3() { if (cap >= 0) fr3(TM3, d, (cap & 0x3fffffff) * sizeof(T), 24); } void sz(int k) { const int c = cap & 0x3fffffff; if (c < k) { const int c2 = 2 * c; rs3(this, k < c2 ? c2 : k, sizeof(T)); } n = k; } };
template <class T> struct L3 : A3<T> { T* loc; L3(int k) { T* const p = (T*)TM3->as(k * sizeof(T) + 16); this->d = p; loc = p; this->cap = k | 0x80000000; } ~L3() { TM3->ds(loc); } };
extern "C" void stp(Ve* v, const SI* s, const Ob3* o) __asm__("fn_00f4d698"); struct Vd { V4 q[2]; u8 nw; };
/* after momusdigital/fnv_decomp, hkpVehicleLinearCastBatchingManager::stepVehiclesUsingCastResults */
struct Cd { V4 q[5]; }; struct Rs { V4 q[5]; }; struct Pt { V4 q[3]; }; struct Jh { int n; u32 z[3]; }; struct Wc { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void fi(const Ve* v, u8 w, Ob3& o); virtual int nc(); virtual int c14(u8 w); virtual int zz(); virtual const Pt* hit(u8 w, const Cd* c); virtual void z17(); virtual void yes(const Ve* v, u8 w, const Pt* h, Ob3& o); virtual void no(const Ve* v, u8 w, Ob3& o); }; struct Ve { u32 z[7]; Vd* d; u32 y[7]; Wc* c; };
struct Bt { Rs* r; Cd* c; Pt* p; Jh* h; }; struct Ob { virtual ~Ob(); u32 m_4; }; struct Vb : Ob { Ar<Ve*> v; };
static inline int tn(const Ar<Ve*>& v) { int t = 0; for (int i = 0; i < v.n; i++) t += v[i]->c->nc(); return t; }
struct Vm : Vb { u16 nw; static inline int AL(int n) { return (n + 15) & ~15; }
void gx(char* b, int nj, Bt& o) const { const int k = tn(v); o.r = (Rs*)b; b += AL(nw * sizeof(Rs)); o.c = (Cd*)b; b += AL(k * sizeof(Cd)); o.p = (Pt*)b; b += AL(k * sizeof(Pt)); o.h = (Jh*)b; }
void sv(const SI* si, int n, void* b) const; };
void Vm::sv(const SI* si, int n, void* b_) const { tm("TtDoVehicles"); const Ar<Ve*>& vr = v; const int nv = vr.n; Bt t; gx((char*)b_, n, t); { L3<Ob3> o(16); const Cd* c = t.c; for (int i = 0; i < nv; i++) { Ve* const ve = vr[i]; const int nn = ve->d->nw; o.sz(nn); Wc* const co = ve->c;  for (u8 w = 0; w < nn; w++) {  const Pt* const h = co->hit(w, c); if (h) co->yes(ve, w, h, o[w]); else co->no(ve, w, o[w]); co->fi(ve, w, o[w]); c += co->c14(w); } stp(vr[i], si, o.d); } tm("Et"); } }
// as ._ZNK2Vm2svEPK2SIiPv 00f55630
