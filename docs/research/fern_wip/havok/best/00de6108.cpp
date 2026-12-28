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

struct Aa { hkV a, b; }; struct Tr; extern const Tr g_id; extern const float g_t[4]; extern V4 g_h;
struct Sh : RO { int m_8, m_12; Sh(int t) : m_8(0), m_12(t) {} virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void ab(const Tr& t, float tol, Aa& o) const; virtual void t0(); virtual void t1(); virtual void t2(); virtual void t3(); virtual void t4(); virtual void t5(); virtual void t6(); virtual void t7(); virtual void t8(); virtual void t9(); virtual void t10(); virtual void t11(); virtual void t12(); virtual void t13(); virtual void t14(); };
struct Cv : Sh { float m_16; Cv(int t, float r) : Sh(t), m_16(r) {} };
struct Ct { Ct() {} virtual ~Ct() {} virtual int num() const; virtual u32 first() const; virtual u32 next(u32 k) const; virtual int s5(); virtual const Sh* get(u32 k, void* buf) const; };
static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }
static inline void ml(hkV& d, V4 a, V4 b) { const V4 z = {0,0,0,0}; d.q = vec_madd(a, b, z); }
struct CL : Cv, Ct { float m_24; hkV m_32, m_48; hkBool m_64; Ar<const Cv*> m_68; void in(const Cv* const* p, int n) { m_68.ss(n); m_16 = p[0]->m_16; for (int i = 0; i < n; i++) { m_68[i] = p[i]; p[i]->addr(); }  m_64 = true; } void up() { 
  V4 mi = spl(3.40282e+38f), ma = spl(-3.40282e+38f);
  for (int i = 0; i < m_68.size(); i++) { Aa b; m_68[i]->ab(g_id, 0.0f, b); mi = vec_min(mi, b.a.q); ma = vec_max(ma, b.b.q); }
  const V4 z = {0,0,0,0}; const V4 su = vec_add(mi, ma); const V4 di = vec_sub(ma, mi); m_48.q = vec_madd(g_h, su, z); m_32.q = vec_madd(g_h, di, z); } CL(const Cv* const* p, int n); void cs2(); };
CL::CL(const Cv* const* p, int n) : Cv(22, 0.0f) { m_24 = 0.05f; in(p, n); up(); }
// as ._ZN2CLC1EPKPK2Cvi 00de6108
