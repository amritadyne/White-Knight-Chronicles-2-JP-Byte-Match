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
static inline V4 half_() { const V4 z = {0.5f,0.5f,0.5f,0.5f}; return z; }
static inline V4 inv_(V4 d) { const V4 i = vec_re(d); return vec_madd(vec_nmsub(i, d, one_()), i, i); }
static inline V4 hd(const W& a, const W& b) { return hsum(vec_madd(a.q, b.q, ZERO())); }
static inline void muls(W& o, const W& a, V4 k) { o.q = vec_madd(a.q, k, ZERO()); }
static inline V4 isq(V4 l) { const V4 z = ZERO(); const V4 r = vec_rsqrte(l); const vector bool int m = vec_cmpeq(z, l); const V4 rr = vec_madd(r, r, z); const V4 h = vec_madd(r, half_(), z); const V4 e = vec_madd(vec_nmsub(l, rr, one_()), h, r); return vec_sel(e, z, m); }
struct M3 { W a, b, c; inline W& col(int i) { return (&a)[i]; } inline const W& col(int i) const { return (&a)[i]; } };
struct Tf4 { W c0, c1, c2, c3; inline W& col(int i) { return (&c0)[i]; } inline const W& col(int i) const { return (&c0)[i]; } };
struct Aa { W a, b; inline void ce(W& r) const { r.q = vec_madd(half_(), vec_add(a.q, b.q), ZERO()); } inline void ha(W& r) const { r.q = vec_madd(half_(), vec_sub(b.q, a.q), ZERO()); } };
static inline void abs_(W& o, const W& a) { o.q = vec_andc(a.q, (V4)sg); }
static inline void setall(W& o, float f) { o.q = sp(f); }
static inline void tp(W& o, const Tf4& t, const W& v) { V4 r = vec_madd(vec_splat(v.q, 0), t.col(0).q, t.col(3).q); r = vec_madd(vec_splat(v.q, 1), t.col(1).q, r); r = vec_madd(vec_splat(v.q, 2), t.col(2).q, r); o.q = r; }
static inline W zv() { W z; z.zero(); return z; }
struct Pr { int k; u32 z[3]; }; static inline bool fk(const Ar<Pr>& a, int k) { for (int i = 0; i < a.n; i++) if (a.d[i].k == k) return true; return false; } struct Rf { u32 vt, x; void ar() __asm__("fn_00c91ca4"); void rr() __asm__("fn_00c922e8"); }; struct Ph : Rf { void* wd; u32 z[27]; Ar<Pr> pr; void sp_(const W& p, float t) __asm__("fn_00e03230"); void ap(int k, void* v) __asm__("fn_00e1fb9c"); inline bool hp(int k) const { const Ar<Pr>& a = pr; for (int i = 0; i < a.size(); i++) if (a[i].k == k) return true; return false; } };
struct In { W p, v; float m_32, m_36, m_40, m_44; W up; float m_64, m_68; Ph* ph; float m_76, m_80; u32 m_84; float m_88, m_92, m_96, m_100, m_104; u32 m_108; u8 m_112; };
struct L1 { u32 v; }; struct Bo { void rl(L1* l) __asm__("fn_00df3ff4"); }; struct Pq { void rl(L1* l) __asm__("fn_00e017d0"); }; extern "C" float fn_00c8cb90(float);
static inline V4 nv(const W& a) { return vec_madd(a.q, vec_splat(isq(hd(a, a)), 0), ZERO()); } static inline void nr(W& a) { a.q = vec_madd(a.q, vec_splat(isq(hd(a, a)), 0), ZERO()); } static inline void sn(W& o, const W& a) { o.q = vec_madd(a.q, vec_splat(isq(hd(a, a)), 0), ZERO()); } struct Cp : Rf { L1 l1, l2; W p, v; Ph* ph; float m_52, m_56; u32 m_60; W up; float m_80, m_84, m_88, m_92, m_96; u32 m_100; float m_104, m_108, m_112; u32 m_116; int m_120; u32 y[4]; Ar<Bo*> bd; Ar<Pq*> qd; float m_164, m_168; u32 m_172; u8 m_176; void re(const In& i) __asm__("xg"); };
void Cp::re(const In& i) { i.ph->ar(); if (ph) ph->rr(); p = i.v; m_52 = i.m_32; m_56 = i.m_36; m_92 = i.m_40; m_80 = i.m_64; m_84 = i.m_68; m_88 = i.m_76; ph = i.ph; m_96 = i.m_80; m_100 = i.m_84; m_104 = i.m_88; m_108 = i.m_92; m_112 = i.m_96; m_164 = fn_00c8cb90(i.m_100); m_168 = i.m_104; m_172 = i.m_108; m_176 = i.m_112;
W& uu = up; uu = i.up; nr(uu); if (ph->wd) ph->sp_(i.p, m_88 + m_92); v.zero(); { Ar<Bo*>& b = bd; for (int k = 0; k < b.size(); k++) b[k]->rl(&l1); b.n = 0; } { Ar<Pq*>& b = qd; for (int k = 0; k < b.size(); k++) b[k]->rl(&l2); b.n = 0; } Ph* f = ph; m_120 = 0; if (!f->hp(0x1300)) f->ap(0x1300, this); }
// as .xg 00ef7438
