#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct Fe { Fe* m_n; }; struct Rw { void* h; int n; void ad(void* p) { n++; *(void**)p = h; h = p; } void ad2(void* p) { const int k = n + 1; void* const o = h; n = k; *(void**)p = o; h = p; } };
struct TN { void* al(int n, int cls) __asm__("fn_00c8f588"); u32 p[9]; int m_24; Rw m_28[40]; void put(int r, void* p, int c) __asm__("fn_00c8e590"); void de(void* p, int n, int cls) __asm__("fn_00c8f930");
  bool fl(int r) const { return m_28[r].n >= m_24; } void fr(int r, void* p, int c) { if (m_28[r].n >= m_24) { put(r, p, c); } else { Rw& w = m_28[r]; w.n++; *(void**)p = w.h; w.h = p; } } };
extern __thread TN* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
#define TT TM
struct BO { BO() {} virtual ~BO() {} virtual void fv(); };
struct RO : BO { u16 m_mem; s16 m_ref; RO() : m_ref(1) {} virtual ~RO() {} virtual void cs(void*, const void*) const;
  void* operator new(__SIZE_TYPE__ n) { RO* b = static_cast<RO*>(TM->al(n, 27)); b->m_mem = (u16)n; return b; }
  void operator delete(void* p) { RO* b = static_cast<RO*>(p); TM->de(p, b->m_mem, 27); }
  void addr() const __asm__("fn_00c91ca4"); void remr() const __asm__("fn_00c922e8"); };
struct AB { void rm(int s) __asm__("fn_00c86620"); void rs(int n, int s) __asm__("fn_00c86700"); };
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  bool lk() const { return (c & 0x40000000) != 0; } int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }
  void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };


static inline TN& gi() { return *TT; } static inline int rw(int n) { if (n == 1000) return 20; if (n == 1001) return 21; if (n == 1002) return 22; if (n == 1003) return 23; if (n == 1004) return 24; if (n <= 24) return 2; return 11; } static inline void dls(void* p, int n, int c) { TT->fr(rw(n), p, c); }
struct Ct { u32 a[8]; void operator delete(void* p) { dls(p, 32, 32); } };
struct T { Ar<Ct*> m_0; Ar<T*> m_c; void c1() { for (int i = 0; i < m_0.size(); i++) { Ct* p = m_0[i]; if (p) delete p; } } void c2() { for (int i = 0; i < m_c.size(); i++) { T* p = m_c[i]; if (p) delete p; } } ~T() { if (!m_0.lk()) { c1(); c2(); } } void operator delete(void* p) { dls(p, 24, 13); } };
struct stub_U : T { ~stub_U(); }; stub_U::~stub_U() {} extern "C" void stub_mk_00f38c28(void* p) { ((T*)p)->~T(); }
// as ._ZN1TD1Ev 00f38c28
