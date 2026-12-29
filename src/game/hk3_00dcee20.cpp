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
struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3 { const char* n; u32 t; u32 w; }; struct E4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt* s = tms; if (s->m_48 > s->m_16) { E3* e = (E3*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4* e = (E4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct Bb { hkBool h; Bb() { h.m_bool = 0; } virtual ~Bb() {} virtual void ad(); virtual void rs() { h = false; } }; struct Bh : Bb { virtual void ad(); }; struct Wn { V4 q; void ng(const W& a) { const V4 z = {0,0,0,0}; q = vec_sub(z, a.q); } void ng(const Wn& a) { const V4 z = {0,0,0,0}; q = vec_sub(z, a.q); } void ng(const V4& a) { const V4 z = {0,0,0,0}; q = vec_sub(z, a); } }; struct Rc { u32 a[43]; }; typedef Rc Ra __attribute__((aligned(16))); struct Fw { float a, b, c, w; }; struct Cp { W p, n; }; struct Pc { float eo; Pc() { eo = 3.40282e+38f; } virtual ~Pc() {} virtual void ad(const void* p); virtual void rs() { eo = 3.40282e+38f; } };
struct Cc : Pc { V4 pa_1; Pc& c; Cc(const W& v, Pc& k) : pa_1(v.q), c(k) {} Cc(const Wn& v, Pc& k) : pa_1(v.q), c(k) {} Cc(const V4& v, Pc& k) : pa_1(v), c(k) {} virtual void ad(const void* p); }; struct Sc : Pc { hkBool h; Cp k; virtual void rs() { h.m_bool = 0; ((Fw&)k.n).w = 3.40282e+38f; eo = 3.40282e+38f; } Sc() { rs(); } virtual void ad(const void* p); };
struct Cx { u32 z[20]; u32 fl; u32 y[8]; };
struct In { u32 z[36]; Wn pt; float x, y, w; } __attribute__((packed, aligned(4))); struct Ti : In { Ti(const In& i) : In(i) {} }; struct Tj : In { Tj() {} void cp(const In& i) { *(In*)this = i; } }; struct Tk : In { Tk(const In& i) : In(i) {} }; struct Bo; extern "C" void lcg(const Bo& a, const Bo& b, const In& i, Pc& c, Pc* s) __asm__("fn_00dd2acc"); extern "C" void lcs(const Bo& a, const Bo& b, const In& i, Pc& c, Pc* s) __asm__("fn_00db3fe0");
/* after momusdigital/fnv_decomp, hkpConvexListAgent / hkpSymmetricAgentLinearCast::staticLinearCast */
struct Bs2 { u32 z[3]; int ty; const void* bv; u32 z2; const void* ch; }; struct Bo { const Bs2* s; u32 k; const void* m; const void* p; Bo() {} Bo(const Bo* q) : m(q->m), p(q) {} void ss(const void* q, u32 kk) { s = (const Bs2*)q; k = kk; } }; struct Bag; typedef Bag* (*Mk)(const Bo&, const Bo&, const In&, void*); struct F2 { Mk mkf; void* a[4]; }; struct Dp { u32 z[104]; unsigned char tb[1024]; unsigned char tp[1024]; F2 f[1]; }; struct Po; struct Bag { u32 z; void* mg; virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void gp(const Bo& a, const Bo& b, const Cx& i, Bh& c); virtual void v5(); virtual void lc(const Bo& a, const Bo& b, const In& i, Pc& c, Pc* s); virtual void pc(const Bo& a, const Bo& b, const In& i, Po& o); virtual void cl(void* o); }; struct Ab : Bag { Bag* bv; Bag* ch; Bag* gm(const Bo& a, const Bo& b, const In& i); Bag* gn(const Bo& a, const Bo& b, const In& i); virtual void lc(const Bo& a, const Bo& b, const In& i, Pc& c, Pc* s); virtual void pc(const Bo& a, const Bo& b, const In& i, Po& o); }; struct Ag : Ab { virtual void lc(const Bo& a, const Bo& b, const In& i, Pc& c, Pc* s); virtual void pc(const Bo& a, const Bo& b, const In& i, Po& o); };
static inline int gix(const Dp* d, int a, int b, const In& i) { if (i.z[20]) return d->tp[a * 32 + b]; return d->tb[a * 32 + b]; } static inline int gi2(const Dp* d, const Bo& a, const Bo& b, const In& i) { return i.z[20] ? d->tp[a.s->ty * 32 + b.s->ty] : d->tb[a.s->ty * 32 + b.s->ty]; } static inline Bag* gna(const Bo& a, const Bo& b, const In& i, void* mg) { const Dp* const d = (const Dp*)i.z[0]; const int t = gix(d, a.s->ty, b.s->ty, i); return d->f[t].mkf(a, b, i, mg); }
/* after momusdigital/fnv_decomp, hkpBvAgent / hkpSymmetricAgentLinearCast */
static inline Bag* gn2(const Dp* d, const Bo& a, const Bo& b, const In& i, void* mg) { const int t = gix(d, a.s->ty, b.s->ty, i); return d->f[t].mkf(a, b, i, mg); }
static inline V4 sgm() { const U4 z = {0x80000000,0x80000000,0x80000000,0}; return (V4)z; }
struct Ps { u16 h[4]; u8 a, b; u16 x : 4, y : 4, z : 8; inline void fl() { const u8 na = a, nb = b; { const u32 t = x; x = y; y = t; } a = nb; b = na; { const int k = nb + na - 1; const u16 t = h[0]; h[0] = h[k]; h[k] = t; } if ((nb & na) == 2) { const u16 t = h[1]; h[1] = h[2]; h[2] = t; } } }; struct Cp2 { W p, n; u32 y[4]; inline void fl() { const W& nn = n; p.q = vec_madd(nn.q, vec_splat(nn.q, 3), p.q); (&p)[1].q = vec_xor(nn.q, sgm()); } }; static inline void nfl(V4* v) { *v = vec_xor(*v, sgm()); }
struct Px3 { Cp2* ff; u32 z[3]; void* cm; u32 z2[771]; W tp_, tn; float t; u32 y[7]; Ps ps; };
struct Px2 { Cp2* ff; u32 z[3]; void* cm; u32 z2[771]; W tp_, tn; float t; u32 y[7]; Ps ps; };
struct Po { Cp2* ff; u32 z[3]; void* cm; u32 z2[771]; W tp_, tn; float t; u32 y[7]; Ps ps; };
typedef Bag* (*Mkx)(const Bo&, const Bo&, const Cx&, void*); static inline Bag* gx(const Dp* d, const Bo& a, const Bo& b, const Cx& i, void* mg) { int t; const int x = a.s->ty, y = b.s->ty; if (i.fl) t = d->tp[x * 32 + y]; else t = d->tb[x * 32 + y]; return ((Mkx)d->f[t].mkf)(a, b, i, mg); }
static inline Bag* gv(const Bo& a, const Bo& b, const Cx& i, void* mg, const Dp* d) { const int x = a.s->ty, y = b.s->ty; int t; if (i.fl) t = d->tp[x * 32 + y]; else t = d->tb[x * 32 + y]; return ((Mkx)d->f[t].mkf)(a, b, i, mg); } static inline Bag* gu(const Bo& a, const Bo& b, const Cx& i, void* mg, const In& j) { const Dp* d = (const Dp*)j.z[0]; const int x = a.s->ty, y = b.s->ty; int t; if (i.fl) t = d->tp[x * 32 + y]; else t = d->tb[x * 32 + y]; return ((Mkx)d->f[t].mkf)(a, b, i, mg); }
static inline Bag* gy(const Bo& a, const Bo& b, const Cx& i, void* mg, const Dp* d) { int t; if (i.fl) t = d->tp[a.s->ty * 32 + b.s->ty]; else t = d->tb[a.s->ty * 32 + b.s->ty]; return ((Mkx)d->f[t].mkf)(a, b, i, mg); } static inline Bag* gz(const Bo& a, const Bo& b, const Cx& i, void* mg) { const int x = a.s->ty, y = b.s->ty; const Dp* d = (const Dp*)i.z[0]; int t; if (i.fl) t = d->tp[x * 32 + y]; else t = d->tb[x * 32 + y]; return ((Mkx)d->f[t].mkf)(a, b, i, mg); }
struct Dq : Dp { Mkx gf(int x, int y, u32 fl) const { int t; if (fl) t = tp[x * 32 + y]; else t = tb[x * 32 + y]; return (Mkx)f[t].mkf; } Mkx gg(int x, int y, const Cx& i) const { int t; if (i.fl) t = tp[x * 32 + y]; else t = tb[x * 32 + y]; return (Mkx)f[t].mkf; } Bag* gh(const Bo& a, const Bo& b, const Cx& i, void* mg) const { return gf(a.s->ty, b.s->ty, i.fl)(a, b, i, mg); } };
inline Bag* Ab::gm(const Bo& a, const Bo& b, const In& i) { return gv(a, b, (const Cx&)i, mg, (const Dp*)i.z[0]); } inline Bag* Ab::gn(const Bo& a, const Bo& b, const In& i) { return gx((const Dp*)i.z[0], a, b, (const Cx&)i, mg); }
inline void Ab::pc(const Bo& a, const Bo& b, const In& i, Po& o) {  tl("LthkpBvAgent", "StcheckBvShape"); const Bs2* const bs = a.s; Bo n(&a); n.ss(bs->bv, 0xffffffff); Bh f; bv->gp(n, b, (const Cx&)i, f); if (f.h.m_bool) { tm("Stchild"); n.s = (const Bs2*)bs->ch; n.k = 0; if (!ch) ch = gv(n, b, (const Cx&)i, mg, (const Dp*)i.z[0]); ch->pc(n, b, i, o); } else if (ch) { ch->cl(o.cm); ch = 0; } tm("lt"); }
void Ag::pc(const Bo& a, const Bo& b, const In& i, Po& o) { Cp2*& ff = o.ff; float& rt = o.t; Cp2* st = ff; const float ot = rt; Ab::pc(b, a, i, o); for (; st < ff; st++) st->fl(); if (rt != ot) { nfl(&o.tn.q); o.ps.fl(); } }
// as ._ZN2Ag2pcERK2BoS2_RK2InR2Po 00dcee20
