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
struct Cp { W p, n; }; struct Pp { u64 a, b; u32 c; } __attribute__((packed, aligned(4))); struct M5 { u32 z[5]; }; struct M2 { u32 a, b; }; struct U1 { u32 a; }; struct U2 { u32 a; U2& operator=(const U2& o) { a = o.a; return *this; } }; struct M1 { U1 q[5]; }; struct M1b { u32 q0, q1, q2, q3, q4; }; inline void c2(U1& d, const U1& s) { d = s; } struct Co { char z[16]; char of; void* ow() const { return (void*)((char*)this + of); } }; struct Rt { char z[6976]; struct { char b; char y[79]; } t[1]; }; struct D2 { int z[31]; Rt* r; };
struct Pq { u32 z[5]; } __attribute__((aligned(16))); struct Ev { float t, v; char ty; void* a; void* b; u32 id; char p2[8]; Cp cp; M5 pr; u32 e[7]; } __attribute__((aligned(16))); struct Src { char z[3104]; Cp cp; float t; int y[3]; float v; int y2[7]; M5 pr; u32 e[7]; }; struct Xa { int z[2]; u32 id; char k; Co* a; Co* b; };
struct Oq { int z[2]; Oq() {} virtual ~Oq() __asm__("fn_00ca29f0"); virtual void v1(); }; struct Os : Oq { Os(char* b, int n) __asm__("fn_00c9ace8"); Os& operator<<(const char* s) __asm__("fn_00ca2abc"); virtual ~Os() {} virtual void v1(); }; struct Er { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int msg(int t, int id, const char* s, const char* f, int l); }; extern Er* g_err_01558b94;
inline void mw(void* d, const void* s, int n) { __builtin_memcpy(d, s, n); } struct A8 { u32 z[2]; }; inline void ma(void* d, const void* s) { *(A8*)d = *(const A8*)s; } inline void mb8(u32* d, const u32* s) { d[0] = s[0]; d[1] = s[1]; } inline void c1(u32& d, const u32& s) { d = s; } inline void c1v(u32* d, const u32* s) { *d = *s; } inline void mc(void* d_, const void* s_, int n) { u32* d = static_cast<u32*>(d_); const u32* q = static_cast<const u32*>(s_); for (int i = n - 1; i >= 0; i--) *d++ = *q++; } struct Ar2 { Ev* d; int n, c; int gs() const { return n; } int cap() const { return c & 0x3fffffff; } Ev* x1(int k) { Ev* const o = d + n; n += k; return o; } Ev* x2(int k) { const int o = n; n = o + k; return d + o; } Ev& x3() { return d[n++]; } Ev* x4(int k) { Ev* const o = &d[n]; n = n + k; return o; } };
/* copy helper and event layout after momusdigital/fnv_decomp, hkpContinuousSimulation::addToiEvent */
struct Sm { int z[3]; D2* d; int y[8]; Ar2 q; void f(const Src& s, const Xa& x); };
void Sm::f(const Src& s, const Xa& x) {  Ar2& qr = q; if (q.cap() == q.gs()) { char b[512]; Os o(b, 512); o << "Toi event queue full, consider using HK_COLLIDABLE_QUALITY_DEBRIS for some objects or increase hkpWorldCinfo::m_sizeOfToiEventQueue"; g_err_01558b94->msg(1, 0xf0323454, b, "Dynamics/World/Simulation/Continuous/hkpContinuousSimulation.cpp", 1043); return; } Ev& e = *q.x2(1); e.t = s.t; e.ty = d->r->t[x.k].b; e.v = s.v; e.cp = s.cp; e.a = x.a->ow(); e.b = x.b->ow(); e.pr = s.pr; e.id = x.id; mc(e.e, s.e, sizeof(e.e) >> 2); }
// as ._ZN2Sm1fERK3SrcRK2Xa 00ee0750
