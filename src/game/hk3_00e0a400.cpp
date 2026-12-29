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
struct En; struct Sh; struct Cd { const Sh* s; u32 k; const void* m; u32 par; }; struct Mi { u32 z[2]; u8 a; u8 m_9; u16 h, l; }; struct Ms { u32 z[40]; };
struct En { virtual ~En(); u16 a, b; u32 w; u32 y; Cd c; u32 z[48]; Mi mi; Ms ms; virtual void w2(); virtual void w3(); virtual void w4(); virtual const void* gms(); void ar() __asm__("fn_00c91ca4"); u16& u(int o) { return *(u16*)((char*)this + o); } u32& i(int o) { return *(u32*)((char*)this + o); } };
struct Op { u8 t; En* e; int a; Op(En* e_, int a_) : t(1), e(e_), a(a_) { } }; struct Wd; extern "C" { void fn_00e3c820(void*, const Op&); void fn_00df46f8(En*, Wd*, const Sh*); void fn_01056ca4(float, float, Ms&); void fn_00e41650(Wd*, En*, u32); void fn_00e427ac(Wd*, En*); void fn_00e38590(Wd*, En*); void fn_00dfbd88(En*); void fn_00e3e358(void*); void fn_00e3d648(void*); }
struct Wd { u32 z[33]; void* m_132; int m_136; int m_140; int m_144; u32 y; s8 m_152; u8 m_153; u8 x[6]; int m_160; u32 v[21]; u32 m_248; u8 q[553]; u8 m_805[2]; u8 m_807;  void ul() { if (--m_144 == 0 && !m_152) ev(); } void ev() { if (m_136) { m_136 = 0; fn_00e3e358(m_132); } if (m_160 == 1 && m_140) { m_140 = 0; fn_00e3d648(m_132); } } void lk() { m_144++; m_153 = 1; } En* add(En* e, u32 a) __asm__("xg"); };
static inline int ff(int c, bool n) { return n ? ~c : c; } static inline void se4(Mi& m, int k, int c0, int c1) { const int x = m.m_9; const int a = (k & 3) < (x & 3) ? ~c0 : c0; const int b = x > k ? ~c1 : c1; m.h = (m.h & 0x3fff) | (a << 14); m.l = (m.l & 0x3fff) | (b << 14); } static inline void se3(Mi& m, int k, const u8* p) { const int x = m.m_9; const int a = (k & 3) < (x & 3) ? ~p[0] : p[0]; const int b = x > k ? ~p[1] : p[1]; m.h = (m.h & 0x3fff) | (a << 14); m.l = (m.l & 0x3fff) | (b << 14); } static inline void se5(Mi& m, int k, const u8* p) { const int x = m.m_9; const int c0 = p[0]; const int c1 = p[1]; const int a = (k & 3) < (x & 3) ? ~c0 : c0; const int b = x > k ? ~c1 : c1; m.h = (m.h & 0x3fff) | (a << 14); m.l = (m.l & 0x3fff) | (b << 14); } static inline void sel(Wd* w, Mi& m) { const u32 k = w->m_807; const u8* p = w->m_805; const u32 c0 = p[0]; const u32 c1 = p[1]; const u32 x = m.m_9; const int a = (k & 3) < (x & 3) ? (~c0) << 14 : c0 << 14; const int b = (int)x > (int)k ? (~c1) << 14 : c1 << 14; m.h = (m.h & 0x3fff) | a; m.l = (m.l & 0x3fff) | b; }
En* Wd::add(En* e, u32 a) { if (m_144) { Op o(e, a); fn_00e3c820(m_132, o); return 0; } fn_00df46f8(e, this, e->c.s); Cd& c = e->c; if (!c.m) c.m = e->gms(); fn_01056ca4(0.0f, 0.0f, e->ms); e->u(234) = 0; e->u(236) = 0; m_153 = 0; e->i(208) = ++m_248; e->ar(); fn_00e41650(this, e, a); sel(this, e->mi); lk(); fn_00e427ac(this, e); fn_00e38590(this, e); fn_00dfbd88(e); ul(); return e; }
// as .xg 00e0a400
