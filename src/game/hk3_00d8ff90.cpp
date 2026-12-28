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
struct AB; void rsf(void* a, int n, int s) __asm__("fn_00c86700"); void rmf(void* a, int s) __asm__("fn_00c86620"); struct AB { void rm(int s) __asm__("fn_00c86620"); void rs(int n, int s) __asm__("fn_00c86700"); };
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  static void cpy(T* d, const T* s, int n) { for (int i = 0; i < n; i++) d[i] = s[i]; }
  Ar& operator=(const Ar& o) { if (cap() < o.n) { if (c >= 0) TM->de(d, cap() * sizeof(T), 24); d = (T*)TM->al(o.n * sizeof(T), 24); c = o.n | (c & 0x40000000); } n = o.n; cpy(d, o.d, n); return *this; }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rsf(this, k < c2 ? c2 : k, sizeof(T)); } }
  void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rmf(this, sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rmf(this, sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rmf(this, sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };
struct Aa { hkV a, b; }; struct Tr; extern const Tr g_id; extern V4 g_h;
static inline V4 mul_(V4 a, V4 b) { const V4 z = {0,0,0,0}; return vec_madd(a, b, z); }
struct S0 : RO { int m_8, m_12; S0(int t) : m_8(0), m_12(t) {} }; struct Sh : S0 { Sh(int t) : S0(t) {} virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void ab(const Tr& t, float tol, Aa& o) const; };
struct Cv : Sh { float m_16; Cv(int t, float r) : Sh(t), m_16(r) {} };

struct Sv { const float* m_0; int m_4, m_8; }; struct hq { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } float& at(int i) { return ((float*)this)[i]; } }; struct FV { hq v[3]; };
void gab(const float* p, int n, int st, Aa& o) __asm__("fn_00d9f428");
struct Cx : Cv { hkV m_32, m_48; Ar<FV> m_64; int m_76; Ar<hkV> m_80; void* m_92; Cx(const Sv& v, const Ar<hkV>& pl, float r); struct Fl3 { float f[3]; }; union Up { const float* f; const char* c; unsigned long u; }; static void cvs(const float* p, int st, int n, Ar<FV>& o) { const int pn = (n + 3) & ~3; o.ss(pn / 4); const float* v = p; int i; for (i = 0; i < n; i++) { o[i / 4].v[0](i & 3) = v[0]; o[i / 4].v[1](i & 3) = v[1]; o[i / 4].v[2](i & 3) = v[2]; v = (const float*)((const char*)v + st); } Up w; w.f = v; Up y; y.c = w.c - st; const float* l = y.f; for (; i < pn; i++) { o[i >> 2].v[0](i & 3) = l[0]; o[i >> 2].v[1](i & 3) = l[1]; o[i >> 2].v[2](i & 3) = l[2]; } } };
Cx::Cx(const Sv& v, const Ar<hkV>& pl, float r) : Cv(6, r) { m_92 = 0; m_80 = pl; const int n = v.m_4; const int st = v.m_8; const float* const p = v.m_0; m_76 = n; cvs(p, st, n, m_64);  Aa a; gab(p, n, st, a); m_32.q = mul_(g_h, vec_sub(a.b.q, a.a.q)); m_48.q = mul_(g_h, vec_add(a.a.q, a.b.q)); }
// as ._ZN2CxC1ERK2SvRK2ArI3hkVEf 00d8ff90
// as ._ZN2CxC2ERK2SvRK2ArI3hkVEf 00d90318
