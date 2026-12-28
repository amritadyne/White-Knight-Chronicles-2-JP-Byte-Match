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
struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3 { const char* n; u32 t; u32 w; }; struct E4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt* s = tms; if (s->m_48 > s->m_16) { E3* e = (E3*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4* e = (E4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline B4 p1_() { const B4 z = {8,9,10,11,20,21,22,23,12,13,14,15,0,0,0,0}; return z; } static inline B4 p2_() { const B4 z = {0,1,2,3,24,25,26,27,4,5,6,7,0,0,0,0}; return z; }
static inline void ri(W& o, const Tf4& t, const W& v) { const V4 a = t.c0.q, b = t.col(1).q, c = t.col(2).q; const V4 h = vec_mergeh(a, c), l = vec_mergel(a, c); const V4 r0 = vec_mergeh(h, b); const V4 r1 = vec_perm(h, b, p1_()), r2 = vec_perm(l, b, p2_()); V4 x = vec_madd(vec_splat(v.q, 0), r0, ZERO()); x = vec_madd(vec_splat(v.q, 1), r1, x); o.q = vec_madd(vec_splat(v.q, 2), r2, x); }
static inline void tip(W& o, const Tf4& t, const W& v) { W d; d.sub(v, t.c3); ri(o, t, d); }
struct Sh { virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void w6(); virtual void w7(); virtual void w8(); virtual void w9(); virtual void w10(); virtual void w11(); virtual void w12(); virtual void w13(); virtual void w14(); virtual void w15(); virtual void gv(const u16* id, int n, W* o) const; u32 z[2]; int ty; float r; }; struct Bo { const Sh* s; u32 k; const Tf4* m; const Bo* p; }; struct In { u32 z[8]; float tol; }; struct Cpt { W p, n; const Bo* a; const Bo* b; }; struct BC { virtual void a0(); virtual void a1(); virtual void ad(const Bo& a, const Bo& b); }; struct Pc { virtual void a0(); virtual void a1(); virtual void ad(const Cpt& c); };
extern "C" void smim(Tf4* o, const Tf4& a, const Tf4& b) __asm__("fn_00c89c3c"); struct Fw { float a, b, c, w; }; static inline float& w4_(W& v) { return ((Fw&)v).w; }
struct Ca { u16 id[4]; u8 da, db; u8 mb : 4; u8 ma : 4; u8 pad; void i1(const Sh* a, const Sh* b, const Tf4& t) __asm__("fn_00eaff00"); void i2(const Sh* a, const Sh* b, const Tf4& t) __asm__("fn_00eb021c"); };
struct Pi { int v; u32 z[3]; Pi& operator=(int i) { v = i; return *this; } operator int() const { return v; } }; struct Rs { W n, p; float d; u32 z[3]; W q, wn; };
struct Gk { Pi da, db, mb, ma, c, d; W va[12]; W vb[11]; void in(const Sh* a, const Sh* b, const Ca& k) { c.v = 0; da.v = k.da; db.v = k.db; mb.v = k.mb; ma.v = k.ma; d.v = 0; a->gv(k.id, da.v, va); b->gv((const u16*)((u32)(k.id + da.v) & 0xfffffffe), db.v, vb); } int gc(const Sh* a, const Sh* b, const Tf4& t, W& o) __asm__("fn_00ea1280"); void cv(const W& s, Rs& o) __asm__("fn_00e9ed44"); void ex(Ca& k) __asm__("fn_00e9e8ec"); };
/* after momusdigital/fnv_decomp, hkpGskBaseAgent */
extern "C" void rot(W* o, const Tf4& t, const W& v) __asm__("fn_00c8dff4"); static inline void setw(W& w, float f) { ((float*)&w)[3] = f; } static inline V4 SR(const float& f) { return vec_splat(vec_lvx(0, &f), 0); } static inline void MV(W& o, const W& n, float f) { o.q = vec_madd(n.q, sp(f), o.q); } static inline void AM(W& o, const W& p, const W& n, float f) { o.q = vec_madd(n.q, sp(f), p.q); } static inline void AM2(W& o, const W& p, const W& n, const float& f) { o.q = vec_madd(n.q, sp(f), p.q); } static inline void AR(W& e, const Rs& R) { e.q = vec_madd(R.n.q, sp(-R.d), R.p.q); } static inline void AR(W& e, const Rs& R, float f) { UF u; u.f[0] = f; const V4 z = vec_splat(u.q, 0); e.q = vec_madd(R.n.q, z, R.p.q); } static inline W MW(const Rs& R, float f) { W e; e.q = vec_madd(R.n.q, sp(f), R.p.q); return e; } static inline void ik(const Bo& a, const Bo& b, Tf4& t, Ca& k) { const Sh* const A = a.s; const Sh* const B = b.s; smim(&t, *a.m, *b.m); if (B->ty == 3) k.i2(A, B, t); else k.i1(A, B, t); } static inline hkBool cpi(const Bo& a, const Bo& b, const In& in, const Ca& k, const Tf4& t, Rs& R) { const Sh* const A = a.s; const Sh* const B = b.s; Gk g; g.in(A, B, k); { W o; const int r = g.gc(A, B, t, o); if (r) return 0; g.cv(o, R); } const Tf4& ta = *a.m; rot(&R.wn, ta, R.n); R.d = R.d - A->r - B->r; if (R.d < in.tol) { UF um; MV(R.p, R.n, -A->r); W e; um.f[0] = -R.d; e.q = vec_madd(R.n.q, vec_splat(um.q, 0), R.p.q); tip(R.q, t, e); return 1; } return 0; }
 void gp(const Bo& a, const Bo& b, const In& in, Pc& c) { tm("TtGsk"); Rs R; Ca k; Tf4 t; { const Sh* const B = b.s; const Sh* const A = a.s; smim(&t, *a.m, *b.m); if (B->ty == 3) k.i2(A, B, t); else k.i1(A, B, t); } if (cpi(a, b, in, k, t, R)) { struct Hx : Cpt { Hx(const Bo* x, const Bo* y) { a = x; b = y; } }; Hx h(&a, &b); tp(h.p, *b.m, R.q); h.n = R.wn; *(float*)((u32)&h.n + 12) = R.d;  c.ad(h); } tm("Et"); }
// as ._Z2gpRK2BoS1_RK2InR2Pc 00de88c8
