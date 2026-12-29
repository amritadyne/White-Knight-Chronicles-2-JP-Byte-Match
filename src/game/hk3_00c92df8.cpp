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
struct Wr { u32 z[4]; Wr(void* b, int n) __asm__("fn_00c9f23c"); ~Wr() __asm__("fn_00c9f8ac"); void w32(int v) __asm__("fn_00c9fc28"); void w16(short v) __asm__("fn_00ca0010"); void raw(const void* p, int n) __asm__("fn_00c9f170"); };
struct Wa { char z[80]; Wa(void* b, int n) __asm__("fn_00c9f23c"); }; struct Cb { virtual ~Cb() { } }; struct Cd : Cb { virtual ~Cd() { } }; struct Ce : Cd { virtual ~Ce() { } }; struct Ck : Ce { u32 z[2]; Ck(int k) __asm__("fn_00ca8f78"); u32 gt() __asm__("fn_00ca90b8"); virtual ~Ck() { } };
struct En { u32 z[5]; void wr(Ck* c) const __asm__("fn_00c943b0"); }; struct Kl; struct Uh { u16 v; short s() const { return v; } }; struct Ti { u32 a, b; union { short m_8; u16 u8_; Uh m_9; }; int uu() const { return (short)u8_; } int sf() const { return m_8; } }; const void* tiv(u32 t) __asm__("fn_00c94a8c"); const Ti& tif(u32 t) __asm__("fn_00c94a8c"); static __attribute__((noinline)) const Ti* stub_00c94a8c(u32 t) { const Ti* r; __asm__ volatile ("" : "=r"(r) : "r"(t)); return r; } struct Tj { short m_8; int sf() const { return m_8; } }; const char* tic(u32 t) __asm__("fn_00c94a8c"); const short* tih(u32 t) __asm__("fn_00c94a8c"); const Ti* tip(u32 t) __asm__("fn_00c94a8c"); u32 tiu(u32 t) __asm__("fn_00c94a8c"); int til(u32 t) __asm__("fn_00c94a8c"); u64 tiq(u32 t) __asm__("fn_00c94a8c"); int sl(const char* s) __asm__("fn_00c86adc");
struct Mb { const char* m_0; const Kl* m_4; const En* m_8; u8 m_12, m_13; u16 m_14; u16 m_16; u16 m_18; u32 m_20; const Kl* gc() const __asm__("fn_00c94ab8"); const En* ge() const __asm__("fn_00c94ac0"); };
struct Kl { const Kl* pr() const { return m_4; } const char* m_0; const Kl* m_4; int m_8; int m_12; const En* m_16; int m_20; const Mb* m_24; int m_28; void wr(Ck* c) const __asm__("xw") __attribute__((noinline)); inline __attribute__((always_inline)) void wi(Ck* c) const; u32 sgn(int f) const __asm__("xg"); };
inline __attribute__((always_inline)) void Kl::wi(Ck* c) const { Wr w(c, 1); w.w32(m_12); for (int i = 0; i < m_20; i++) m_16[i].wr(c); w.w32(m_20);
for (int j = 0; j < m_28; j++) { const Mb& m = m_24[j]; u8 ty = m.m_12; u16 cn = m.m_14; const char* nm = m.m_0; const En* en = m.m_8; const Kl* k = m.m_4; u16 fl = m.m_16; u8 st = m.m_13; if (ty == 24 || ty == 31) { const void* t = tiv(st); fl ^= (short)*(const u16*)((const char*)t + 8) * 8; st = 0; } short az = 0; if (fl & 1024) { if (st) az = st; fl ^= 1024; st = ty; ty = 19; }
 if (k && m.m_12 != 20 && m.m_13 != 20) { const Kl* q = m.gc(); while (q) { q->wr(c); q = q->m_4; } } if (en) m.ge()->wr(c); w.raw(nm, sl(nm)); w.w16(ty); w.w16(st); if (az) w.w16(az); w.w16(cn); w.w16(fl); } w.w32(m_28); }
__attribute__((noinline)) void Kl::wr(Ck* c) const { wi(c); }
u32 Kl::sgn(int f) const { Ck c(0); f = f & 1; const Kl* k = this; while (k) { k->wi(&c); k = f ? 0 : k->m_4; } return c.gt(); }
// as .xg 00c93e80
// as .xw 00c92df8
