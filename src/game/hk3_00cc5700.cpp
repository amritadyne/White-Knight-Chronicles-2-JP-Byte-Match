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
  Ar(int*) {} Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }
  void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };

#undef TM
struct TN { void* al(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TN* TT __asm__("hkThreadMemory__s_threadMemoryInstance");
#define TM TT
inline void* operator new(__SIZE_TYPE__, void* const& p) { return p; }
struct E { u32 a[9]; };
struct A3 : Ar<E> { A3() {}
  A3(const A3& o) : Ar<E>((int*)0) { E* const p = (E*)TM->al(o.n * sizeof(E), 24); n = o.n; d = p; c = o.n; cp(p, o.d, o.n); } static void cp(E* a, const E* s, int k) { for (int i = 0; i < k; i++) a[i] = s[i]; } };
template <class T> struct Au {
  static void ds(T* p, int n) { for (int i = 0; i < n; i++) p[i].~T(); }
  static void cs(T* p, int n) { for (int i = 0; i < n; i++) new (p + i) T; }
  static void cc(T* p, int n, const T* s) { for (int i = 0; i < n; i++) new (p + i) T(s[i]); } };
struct Pq { void* d; int n; int c; int cap() const { return c & 0x3fffffff; } void i() { d = 0; n = 0; c = 0x80000000; } };
struct AA : Ar<A3> {
void rx(int w) { if (((const Pq*)this)->cap() < w) rs(w, sizeof(A3)); }
static void cn(A3* a, const A3* s, int k) { for (int i = 0; i < k; i++) new (a + i) A3(s[i]); } static void ds(A3* a, int k) { for (int i = 0; i < k; i++) a[i].~A3(); } static void ns(A3* a, int k) { for (int i = 0; i < k; i++) new (a + i) A3; } static void ns(A3* a, int j, int k) { for (int i = j; i < k; i++) new (a + i) A3; }   void sz(int k) { const int o = n; if (k < o) { for (int i = k; i < o; i++) d[i].~A3(); } else { const int f = c; const int cp = f & 0x3fffffff; if (cp < k) { int c2 = 2 * cp; int w = k < c2 ? c2 : k; A3* const od = d; new (this) Ar<A3>; if (((const Pq*)this)->cap() < w) rs(w, sizeof(A3)); { A3* const nd = (A3*)((const Pq*)this)->d; const u32 m = o; for (int i = 0; i < (int)m; i++) new (nd + i) A3(od[i]); } n = o; for (int i = 0; i < o; i++) od[i].~A3(); if (f >= 0) TM->de(od, cp * sizeof(A3), 24); } { A3* const p = d; for (int i = o; i < k; i++) new (p + i) A3; } } n = k; } };
static inline void szf(AA& a, int k) { a.sz(k); } static inline void szp(AA* a, int k) { a->sz(k); }
static inline void szu2(void* a, int k) { ((AA*)a)->sz(k); } static inline void szu3(unsigned long a, int k) { ((AA*)a)->sz(k); }
extern float g_f; extern const char g_n[];
struct X0 { AA m_0; }; struct X : X0 { Ar<char> m_12; int m_24, m_28; const char* m_32; X(int c, int w, int h); void set(int w, int h) { m_24 = w; m_28 = h; } void clr() { for (int i = 0; i < m_0.n; i++) m_0[i].n = 0; } };
X::X(int c, int w, int h) { g_f = 16666.6f; m_12.rv(c); m_32 = "Physics"; AA& q = m_0; union { AA* x; AA* a; } u_; u_.x = &q; u_.a->sz(w + h); m_28 = h; m_24 = w; m_12.n = 0; for (int i = 0; i < q.n; i++) q[i].n = 0; }
// as ._ZN1XC1Eiii 00cc5700
// as ._ZN1XC2Eiii 00cc5b70
