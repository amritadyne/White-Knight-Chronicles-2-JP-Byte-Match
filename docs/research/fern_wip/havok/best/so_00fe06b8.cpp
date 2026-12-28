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
#include <ppu_intrinsics.h>
struct Sh { u32 z[3]; int ty; }; struct Bo { const Sh* s; u32 k; const void* m; const void* p; }; struct Cp { W a, b, c; };
template <class T> struct Pp { T p; u32 z[3]; } __attribute__((aligned(16))); struct A16 { u32 z[4]; } __attribute__((aligned(16)));
struct Bc { float eo; Bc() { rs(); } virtual ~Bc() {} virtual void ad(const Cp& p); void rs() { eo = 3.40282e38f; } }; struct Fb : Bc { Pp<Cp*> nx, st; Pp<int> cp, n; Fb(Cp* p, int c) { nx.p = p; st.p = p; cp.p = c; n.p = 0; } virtual void ad(const Cp& p); };
struct Bs { char c[4]; }; struct In; struct Ic; struct Dc; struct F2 { void* a; void (*pn)(const Bo&, const Bo&, const In&, Bs&); void (*cl)(const Bo&, const Bo&, const In&, Bc&); void (*lc)(const Bo&, const Bo&, const Ic&, Bc&, Bc*); u32 z; }; struct Dp { u32 z[104]; unsigned char tb[2048]; F2 f[1]; };
struct Dq { A16 d; }; struct Pd { union { Dp* p; u64 a; }; u64 b;  } __attribute__((aligned(8))); struct In { Pd d; u32 z1[4]; float tol; u32 z2[3]; Pd fi; u32 z3[20]; In() {} }; struct __attribute__((aligned(16))) St { float ed; int mi; St() : ed(0.01f), mi(20) {} }; struct Ic : In { W path; float mp; float st; const St* cf; Ic() {} };
struct Hh { u32 z[6]; float t; }; extern const Hh g_141 __asm__("lbl_0141e160"); extern "C" int fin(void* q, void* a, void* b, int c) __asm__("fn_010577c4");
static inline void cp4(void* d, const void* s, int n) { const V4* i = (const V4*)s; V4* o = (V4*)d; do { *o++ = *i++; } while (--n > 0); } extern const V4 on_ __asm__("lbl_0120e1d0"); extern const V4 hh_ __asm__("lbl_0120e230"); static inline V4 one2() { return on_; } static inline V4 haf2() { return hh_; } static inline V4 isr(V4 l) { const V4 r = vec_rsqrte(l); const V4 h = vec_madd(r, haf2(), ZERO()); const V4 rr = vec_madd(r, r, ZERO()); return vec_sel(vec_madd(vec_nmsub(l, rr, one2()), h, r), ZERO(), vec_cmpeq(ZERO(), l)); } static inline float len(const W& p) { const V4 l = hd(p, p); return fst(vec_madd(isr(l), l, ZERO())); }
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
/* after momusdigital/fnv_decomp, hkCpuPairGetClosestPointsJob / hkCpuPairLinearCastJob */
struct Cm { const Bo* a; const Bo* b; u32 z[2]; W fr, to; Cp* r; int cap; int nh; Cp* r2; int cap2; int nh2; u32 y[2]; }; static inline Bc* pick(const Cm& c, Fb& g) { return c.r2 ? &g : 0; } struct Jb { u32 z[4]; const In* in; u32 y; float tol, mp; float ed; int mi; u32 x; Cm* cm; int n; };
static inline void core(const Jb* j) { const int n = j->n; const Cm* const cb = j->cm; const In* ci = j->in; Cp bf[16]; Fb f(bf, 16); Cp bg[16]; Fb g(bg, 16); St s; s.ed = j->ed; s.mi = j->mi; Ic t; t.mp = g_141.t; t.tol = j->tol; t.d = ci->d; t.fi = ci->fi; t.cf = &s; s.ed = j->ed; s.mi = j->mi; t.mp = g_141.t; t.d = ci->d; t.tol = j->tol; t.fi = ci->fi; t.cf = &s; char* cu = (char*)cb; for (int i = 0; i < n; i++, cu += sizeof(Cm)) { Cm* const cc = (Cm*)cu; Cm& c = *cc;  t.tol = j->tol; const Sh* const sa = c.a->s; const Sh* const sb = c.b->s; t.path.sub(c.to, c.fr); t.st = len(t.path); t.mp = j->mp; new (&f) Fb(bf, c.cap); if (c.r2) new (&g) Fb(bg, c.cap2); const Dp* const d = ci->d.p; __asm__ volatile (""); d->f[d->tb[sa->ty * 32 + sb->ty]].lc(*c.a, *c.b, t, f, c.r2 ? &g : 0); c.nh = (u16)f.n.p; c.nh2 = (u16)g.n.p; if (c.nh > 0) cp4(c.r, bf, c.nh * 3); if (c.r2 && c.nh2 > 0) cp4(c.r2, bg, c.nh2 * 3); } }
int jb(void* q, Jb* PJ) { tm("TtCollQueryPairLinearCast"); core(PJ); tm("Et"); return fin(q, PJ, PJ, 0); }
// as ._Z2jbPvP2Jb 00fe06b8
