from hv1 import *; from cds import *; import itertools
t=H()+'''
#undef TM
struct TN { void* al(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TN* TT __asm__("hkThreadMemory__s_threadMemoryInstance");
#define TM TT
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct E { u32 a[9]; };
struct A3 : Ar<E> { A3() {}
  A3(const A3& o) { d = (E*)TM->al(o.n * sizeof(E), 24); n = o.n; c = o.n; const E* s = o.d; for (int i = 0; i < n; i++) d[i] = s[i]; } };
template <class T> struct Au {
  static void ds(T* p, int n) { for (int i = 0; i < n; i++) p[i].~T(); }
  static void cs(T* p, int n) { for (int i = 0; i < n; i++) new (p + i) T; }
  static void cc(T* p, int n, const T* s) { for (int i = 0; i < n; i++) new (p + i) T(s[i]); } };
struct AA : Ar<A3> {
  void sz(int k) { const int o = n;
    if (k < o) { Au<A3>::ds(d + k, o - k); }
    else { const int f = c; const int cp = f & 0x3fffffff; if (cp < k) { int c2 = 2 * cp; int w = k < c2 ? c2 : k; A3* const od = d; c = 0x80000000; n = 0; d = 0; if (0 < w) rs(w, sizeof(A3)); Au<A3>::cc(d, o, od); n = o; Au<A3>::ds(od, o); if (f >= 0) TM->de(od, cp * sizeof(A3), 24); }
      Au<A3>::cs(d + o, k - o); }
    n = k; } };
extern float g_f; extern const char g_n[];
struct X { AA m_0; Ar<char> m_12; int m_24, m_28; const char* m_32; X(int c, int w, int h); };
X::X(int c, int w, int h) { g_f = 1.5f; m_12.rv(c); m_32 = "Physics"; m_0.sz(w + h); m_12.n = 0; m_28 = h; m_24 = w; for (int i = 0; i < m_0.n; i++) m_0[i].n = 0; }
// as ._ZN1XC1Eiii 00cc5700
'''
if __name__=='__main__': go('00cc5700',t,w=190,m=60)
