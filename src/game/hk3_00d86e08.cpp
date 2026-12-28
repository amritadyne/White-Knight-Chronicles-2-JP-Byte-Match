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
struct W { V4 q; W() {} inline void am(const W& a, const W& b); inline void sm(const W& a, const W& b); inline void am(V4 x); inline void am2(V4 x); W(const W& o) : q(o.q) {} W& operator=(const W& o) { q = o.q; return *this; }
 inline void setf(float x, float y, float z, float w = 0.0f) { UF u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.i[3] = 0; q = u.q; } inline void mi(const W& a, const W& b) { q = vec_min(a.q, b.q); } inline void ma(const W& a, const W& b) { q = vec_max(a.q, b.q); } inline void zero() { q = ZERO(); } inline void sub(const W& a, const W& b) { q = vec_sub(a.q, b.q); } inline void add(const W& a, const W& b) { q = vec_add(a.q, b.q); }
 inline void mul4(const W& a, const W& b) { q = vec_madd(a.q, b.q, ZERO()); } inline void mul(const W& a, float f) { q = vec_madd(a.q, sp(f), ZERO()); }
 inline void crs(const W& a, const W& b) { const V4 X = vec_madd(vec_perm(a.q, a.q, pa), vec_perm(b.q, b.q, pb), ZERO()); q = vec_nmsub(vec_perm(a.q, a.q, pb), vec_perm(b.q, b.q, pa), X); }
 inline float dot3(const W& b) const { return fst(hsum(vec_madd(q, b.q, ZERO()))); } inline float len2() const { return dot3(*this); } inline float& at(int i) { return ((float*)&q)[i]; } inline const float& at(int i) const { return ((const float*)&q)[i]; }
 inline bool eq3(const W& b, float t) const { const V4 d = vec_andc(vec_sub(q, b.q), (V4)sg); U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[14], m); return vec_all_eq(m, (U4)vec_splat_s32(-1)); } };
struct SR { V4 v; SR() {} SR(V4 q) : v(q) {} SR(const SR& o) : v(o.v) {} inline float get() const { return fst(v); } };
static inline V4 one_() { const V4 z = {1.0f,1.0f,1.0f,1.0f}; return z; }
extern V4 hh_; static inline V4 half_() { return hh_; }
static inline V4 inv_(V4 d) { const V4 i = vec_re(d); return vec_madd(vec_nmsub(i, d, one_()), i, i); }
static inline V4 hd(const W& a, const W& b) { return hsum(vec_madd(a.q, b.q, ZERO())); }
static inline void muls(W& o, const W& a, V4 k) { o.q = vec_madd(a.q, k, ZERO()); }
static inline V4 isq(V4 l) { const V4 r = vec_rsqrte(l); const V4 rr = vec_madd(r, r, ZERO()); const V4 h = vec_madd(r, half_(), ZERO()); return vec_sel(vec_madd(vec_nmsub(l, rr, one_()), h, r), ZERO(), vec_cmpeq(ZERO(), l)); }
struct M3 { W a, b, c; inline W& col(int i) { return (&a)[i]; } inline const W& col(int i) const { return (&a)[i]; } };
struct Tf4 { W c0, c1, c2, c3; inline W& col(int i) { return (&c0)[i]; } inline const W& col(int i) const { return (&c0)[i]; } };
struct Aa { W a, b; inline void ce(W&) const; inline void ha(W&) const; inline void ce2(W&) const; inline void ha2(W&) const; };
static inline void mls(W& o, const W& a, const W& s, int i);
struct Tr; extern const Tr idv __asm__("lbl_015571c0"); struct Sh { virtual ~Sh(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5();virtual void ga(const Tr& t, float f, Aa& o) const; }; struct Ci { const Sh* m_0; u32 a[3]; }; struct LS { u32 z[6]; Ar<Ci> m_24; u32 y[3]; W m_48, m_64; void ra(Aa& o); };
static inline void mulk(W& o, V4 k, const W& a) { o.q = vec_madd(k, a.q, ZERO()); } static inline void cen(W& o, const Aa& b) { o.add(b.a, b.b); mulk(o, half_(), o); } static inline void hal(W& o, const Aa& b) { o.sub(b.b, b.a); mulk(o, half_(), o); }
static inline V4 mn(const W& a, const W& b) { return vec_min(a.q, b.q); }
static inline V4 avec(const Aa& b) { return vec_add(b.a.q, b.b.q); } static inline V4 svec(const Aa& b) { return vec_sub(b.b.q, b.a.q); } static inline V4 avec2(const Aa& b) { W c; c.add(b.a, b.b); return c.q; } static inline V4 svec2(const Aa& b) { W c; c.sub(b.b, b.a); return c.q; } static inline V4 av3(const W& a, const W& b) { return vec_add(a.q, b.q); } static inline V4 sv3(const W& a, const W& b) { return vec_sub(a.q, b.q); }
inline void Aa::ce(W& r) const { r.q = vec_madd(half_(), vec_add(a.q, b.q), ZERO()); } inline void Aa::ha(W& r) const { r.q = vec_madd(half_(), vec_sub(b.q, a.q), ZERO()); } inline void Aa::ce2(W& r) const { r.add(a, b); r.q = vec_madd(half_(), r.q, ZERO()); } inline void Aa::ha2(W& r) const { r.sub(b, a); r.q = vec_madd(half_(), r.q, ZERO()); } inline void W::am(const W& a, const W& b) { q = vec_madd(half_(), vec_add(a.q, b.q), ZERO()); } inline void W::sm(const W& a, const W& b) { q = vec_madd(half_(), vec_sub(a.q, b.q), ZERO()); } inline void W::am(V4 x) { q = vec_madd(half_(), x, ZERO()); } inline void W::am2(V4 x) { q = vec_madd(x, half_(), ZERO()); } static inline void cn(const Aa& o, W& r) { r.q = vec_madd(half_(), avec(o), ZERO()); } static inline void hl(const Aa& o, W& r) { r.q = vec_madd(half_(), svec(o), ZERO()); }
void LS::ra(Aa& o) { m_24[0].m_0->ga(idv, 0.0f, o); for (int i = 1; i < m_24.size(); i++) { Aa a; m_24[i].m_0->ga(idv, 0.0f, a); o.a.mi(o.a, a.a); o.b.ma(o.b, a.b); } m_64.q = vec_madd(half_(), avec(o), ZERO()); m_48.q = vec_madd(half_(), svec(o), ZERO()); }
// as ._ZN2LS2raER2Aa 00d86e08
