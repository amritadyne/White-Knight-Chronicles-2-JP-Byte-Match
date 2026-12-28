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
  void ss0() { n = 0; } void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};

extern const V4 g_0120e230; extern const V4 g_0120e1d0; extern "C" float cosf_(float) __asm__("fn_00c8cb90");
static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, g_0120e1d0), h, r); return vec_sel(e, z, m); }
static inline V4 dt3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); }
struct hkV { V4 q; void n4() { V4* const p = &q; const V4 z = {0,0,0,0}; const V4 v = *p; *p = vec_madd(v, vec_splat(isq(dt3(v, v)), 0), z); } void nz3(const hkV& o) { q = o.q; n3(); } void nz5(const hkV* o) { q = o->q; const V4 z = {0,0,0,0}; q = vec_madd(q, vec_splat(isq(dt3(q, q)), 0), z); } void n3() { const V4 z = {0,0,0,0}; q = vec_madd(q, vec_splat(isq(dt3(q, q)), 0), z); } void nz(const hkV& o) { const V4 z = {0,0,0,0}; V4 u = o.q; q = vec_madd(u, vec_splat(isq(dt3(u, u)), 0), z); } void nz2(const hkV& o) { const V4 z = {0,0,0,0}; q = vec_madd(o.q, vec_splat(isq(dt3(o.q, o.q)), 0), z); } void zero() { const V4 z = {0,0,0,0}; q = z; } };
static inline void nrm(hkV& v) { v.n3(); } static inline void nz4(hkV& v, const hkV& o) { v.q = o.q; v.n3(); } static inline void nrm4(float* p) { const V4 z = {0,0,0,0}; V4 v = vec_ld(0, p); vec_st(vec_madd(v, vec_splat(isq(dt3(v, v)), 0), z), 0, p); }
struct Pr { u32 k; u32 pad; u64 v; }; static inline int fk(const Ar<Pr>& a, u32 k) { for (int i = 0; i < a.n; i++) if (a.d[i].k == k) return i; return -1; }
struct Wrl { u32 a; };
struct Ph : RO { Wrl* m_8; u32 p[27]; Ar<Pr> m_78; void spl(const hkV& p, float tol) __asm__("fn_00e03230"); void ap(u32 k, const void* v) __asm__("fn_00e1fb9c");
  bool has(u32 k) const { const Ar<Pr>& q = m_78; for (int i = 0; i < q.n; i++) if (q.d[i].k == k) return true; return false; } };
struct La { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); }; struct Lb { virtual void b0(); virtual void b1(); virtual void b2(); };
struct Bo { void rl(La*) __asm__("fn_00df3ff4"); }; struct Pt { void rl(Lb*) __asm__("fn_00e017d0"); };
struct Ci { hkV m_0, m_10; float m_20, m_24, m_28, m_2c; hkV m_30; float m_40, m_44; Ph* m_48; float m_4c, m_50; int m_54; float m_58, m_5c, m_60, m_64, m_68; int m_6c; hkBool m_70; };
struct Px : RO, La, Lb { hkV m_10; hkV m_20; Ph* m_30; float m_34, m_38; hkV m_40; float m_50, m_54, m_58, m_5c, m_60; int m_64; float m_68, m_6c, m_70; Ar<Pr> m_74; Ar<Pr> m_80; Ar<Bo*> m_8c; Ar<Pt*> m_98; float m_a4, m_a8; int m_ac; hkBool m_b0;
  Px(const Ci& c); virtual ~Px(); virtual void p1(); virtual void p2(); virtual void a0(); virtual void b0(); void rfl(); void as(const Ci& c); };
inline void Px::rfl() { Ar<Bo*>& A = m_8c; for (int i = 0; i < A.n; i++) A[i]->rl(this); A.n = 0; Ar<Pt*>& B = m_98; for (int i = 0; i < B.n; i++) B[i]->rl(this); B.n = 0; }
inline void Px::as(const Ci& c) { c.m_48->addr(); if (m_30) m_30->remr(); m_10 = c.m_10; m_34 = c.m_20; m_38 = c.m_24; m_5c = c.m_28; m_50 = c.m_40; m_54 = c.m_44; m_58 = c.m_4c; m_30 = c.m_48; m_60 = c.m_50; m_64 = c.m_54; m_68 = c.m_58; m_6c = c.m_5c; m_70 = c.m_60; m_a4 = cosf_(c.m_64); m_a8 = c.m_68; m_ac = c.m_6c; m_b0 = c.m_70;
  { hkV& u = m_40; u.q = c.m_30.q; u.n3(); } }
Px::Px(const Ci& c) : m_30(0) { as(c); if (m_30->m_8) m_30->spl(c.m_0, m_58 + m_5c); m_20.zero(); rfl(); m_74.n = 0; if (!m_30->has(4864)) m_30->ap(4864, this); }
// as ._ZN2PxC1ERK2Ci 00efabf0
// as ._ZN2PxC2ERK2Ci 00efaf28
