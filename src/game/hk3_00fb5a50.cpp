#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct TM_ { void* al(int n, int cls) __asm__("fn_01057264"); void de(void* p, int n, int cls) __asm__("fn_01057194"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct BO { BO() {} virtual ~BO() {} virtual void fv(); };
struct RO : BO { u16 m_mem; s16 m_ref; RO() : m_ref(1) {} virtual ~RO() {} virtual void cs(void*, const void*) const;
  void* operator new(__SIZE_TYPE__ n) { RO* b = static_cast<RO*>(TM->al(n, 27)); b->m_mem = (u16)n; return b; }
  void operator delete(void* p) { RO* b = static_cast<RO*>(p); TM->de(p, b->m_mem, 27); }
  void addr() const __asm__("fn_00c91ca4"); void remr() const __asm__("fn_00c922e8"); };
struct AB { void rm(int s) __asm__("fn_010572f4"); void rs(int n, int s) __asm__("fn_010571c4"); };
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

struct Fv { float x, y, z, w; void st(const float* p) { x = p[0]; y = p[1]; z = p[2]; w = p[3]; } };
template <class T> struct Az { T* d; int n; int c; Az() : d(0), n(0), c(0x80000000) {} Az(int k) { d = (T*)TM->al(k * sizeof(T), 24); n = k; c = k; } Az(const Az& o) : d(0), n(0), c(0x80000000) { *this = o; } ~Az() { if (c >= 0) TM->de(d, cap() * sizeof(T), 24); } int cap() const { return c & 0x3fffffff; } T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; }
  static void cpy(T* d, const T* s, int n) { for (int i = 0; i < n; i++) d[i] = s[i]; }
  Az& operator=(const Az& o) { if (cap() < o.n) { if (c >= 0) TM->de(d, cap() * sizeof(T), 24); d = (T*)TM->al(o.n * sizeof(T), 24); c = o.n | (c & 0x40000000); } n = o.n; cpy(d, o.d, n); return *this; } };

extern "C" __attribute__((noinline)) void stub_00fa9758(int m, const Az<Fv>& P, Az<float>& K, int z, int p, float tol, int& nn, Az<float>& U, Az<Fv>& Q) { nn = m + z + p; U.n = (int)tol; Q.n = P.n + K.n; }
void wfiu(int n, const float* par, const Fv* pts, int p, float tol, int* nk, float* kn, int* nc, Fv* ct) {
   int nn; Az<Fv> P(n); { Az<float> K(n);  const float* v_ = (const float*)pts; for (int i = 0; i < n; i++) { K[i] = par[i]; for (int j = 0; j < 4; j++) (&P[i].x)[j] = (&pts[i].x)[j]; }
  Az<Fv> Q; Az<float> U; { const int m_ = n - 1; Az<float> T_(K); stub_00fa9758(m_, P, T_, 0, p, tol, nn, U, Q); }*nc = nn + 1; *nk = p + nn + 2; for (int i = 0; i < *nc; i++) { for (int j = 0; j < 4; j++) (&ct[i].x)[j] = (&Q[i].x)[j]; } for (int i = 0; i < *nk; i++) kn[i] = U[i];  } }
// as ._Z4wfiuiPKfPK2FvifPiPfS4_PS1_ 00fb5a50
