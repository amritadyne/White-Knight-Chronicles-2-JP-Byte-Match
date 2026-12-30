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
struct Vc { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void add(const Vc& o) { q = vec_add(q, o.q); } void sub(const Vc& o) { q = vec_sub(q, o.q); } void mul(const SR& s) { q = vec_madd(q, s.v, ZERO()); } void smul(const SR& s, const Vc& o) { q = vec_madd(o.q, s.v, ZERO()); } void mulv(V4 s) { q = vec_madd(q, s, ZERO()); } void smulv(V4 s, const Vc& o) { q = vec_madd(o.q, s, ZERO()); } };
struct Q4 { Vc a, b, c, d; Vc& g(int i) { return (&a)[i]; } const Vc& g(int i) const { return (&a)[i]; } float& operator()(int r, u32 k) { return g(k)(r); } const float& operator()(int r, u32 k) const { return g(k)(r); } };
static inline float fab(float f) { float r; __asm__("fabs %0,%1" : "=f"(r) : "f"(f)); return r; } static inline void smq(Q4& o, float f, const Q4& t) { const V4 k = sp(f); o.g(0).smulv(k, t.g(0)); o.g(1).smulv(k, t.g(1)); o.g(2).smulv(k, t.g(2)); o.g(3).smulv(k, t.g(3)); } static inline void sms(Q4& o, const SR& f, const Q4& t) { o.g(0).smul(f, t.g(0)); o.g(1).smul(f, t.g(1)); o.g(2).smul(f, t.g(2)); o.g(3).smul(f, t.g(3)); } static inline void smr(Q4& o, V4 f, const Q4& t) { const V4 k = vec_splat(f, 0); o.g(0).smulv(k, t.g(0)); o.g(1).smulv(k, t.g(1)); o.g(2).smulv(k, t.g(2)); o.g(3).smulv(k, t.g(3)); }
enum HR { OK, FL };
static inline HR inv(Q4& m, float e) { Q4 t; const float a0 = m(0,0) * m(1,1) - m(0,1) * m(1,0); const float a1 = m(0,0) * m(1,2) - m(0,2) * m(1,0); const float a2 = m(0,0) * m(1,3) - m(0,3) * m(1,0); const float a3 = m(0,1) * m(1,2) - m(0,2) * m(1,1); const float a4 = m(0,1) * m(1,3) - m(0,3) * m(1,1); const float a5 = m(0,2) * m(1,3) - m(0,3) * m(1,2); const float b0 = m(2,0) * m(3,1) - m(2,1) * m(3,0); const float b1 = m(2,0) * m(3,2) - m(2,2) * m(3,0); const float b2 = m(2,0) * m(3,3) - m(2,3) * m(3,0); const float b3 = m(2,1) * m(3,2) - m(2,2) * m(3,1); const float b4 = m(2,1) * m(3,3) - m(2,3) * m(3,1); const float b5 = m(2,2) * m(3,3) - m(2,3) * m(3,2); const float det = a0 * b5 - a1 * b4 + a2 * b3 + a3 * b2 - a4 * b1 + a5 * b0; UF u; u.f[0] = 1.0f / det; const V4 q = u.q; if (fab(det) <= e) return FL; t(0,0) = m(1,1) * b5 - m(1,2) * b4 + m(1,3) * b3; t(1,0) = -m(1,0) * b5 + m(1,2) * b2 - m(1,3) * b1; t(2,0) = m(1,0) * b4 - m(1,1) * b2 + m(1,3) * b0; t(3,0) = -m(1,0) * b3 + m(1,1) * b1 - m(1,2) * b0; t(0,1) = -m(0,1) * b5 + m(0,2) * b4 - m(0,3) * b3; t(1,1) = m(0,0) * b5 - m(0,2) * b2 + m(0,3) * b1; t(2,1) = -m(0,0) * b4 + m(0,1) * b2 - m(0,3) * b0; t(3,1) = m(0,0) * b3 - m(0,1) * b1 + m(0,2) * b0; t(0,2) = m(3,1) * a5 - m(3,2) * a4 + m(3,3) * a3; t(1,2) = -m(3,0) * a5 + m(3,2) * a2 - m(3,3) * a1; t(2,2) = m(3,0) * a4 - m(3,1) * a2 + m(3,3) * a0; t(3,2) = -m(3,0) * a3 + m(3,1) * a1 - m(3,2) * a0; t(0,3) = -m(2,1) * a5 + m(2,2) * a4 - m(2,3) * a3; t(1,3) = m(2,0) * a5 - m(2,2) * a2 + m(2,3) * a1; t(2,3) = -m(2,0) * a4 + m(2,1) * a2 - m(2,3) * a0; t(3,3) = m(2,0) * a3 - m(2,1) * a1 + m(2,2) * a0;  smr(m, q, t); return OK; }
static inline void sw(float& a, float& b) { const float t = a; a = b; b = t; }
static inline V4 h4(V4 d) { const V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(e, e, 4)); } static inline float d4(const Vc& a, const Vc& b) { return fst(h4(vec_madd(a.q, b.q, ZERO()))); } static inline void tr(Q4& m) { sw(m(0,1), m(1,0)); sw(m(0,2), m(2,0)); sw(m(0,3), m(3,0)); sw(m(1,2), m(2,1)); sw(m(1,3), m(3,1)); sw(m(2,3), m(3,2)); } static inline void mu(Q4& o, const Q4& a, const Q4& b) { Q4 t; t.a.q = a.a.q; t.b.q = a.b.q; t.c.q = a.c.q; t.d.q = a.d.q; tr(t); for (int i = 0; i < 4; i++) { Vc& r = o.g(i); for (int j = 0; j < 4; j++) r(j) = d4(t.g(j), ((Q4&)b).g(i)); } }
struct Kx { float f[8]; }; extern const Kx g_e __asm__("lbl_0141e160");
void xg(Q4& o, const Q4& a, const Q4& b) __asm__("xg"); void xg(Q4& o, const Q4& a, const Q4& b) { Q4 k; { k.a = b.a; k.b = b.b; k.c = b.c; k.d = b.d; } inv(k, g_e.f[6]); mu(o, a, k); }
// as .xg 00fd0250
