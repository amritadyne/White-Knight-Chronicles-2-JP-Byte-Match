#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32);  }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
#define NW(T, t) new (fn_0002baf8(sizeof(T), K(t))) T
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) Fv(K(t), p, n)
#define AL(t, n) Al(K(t), n)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
L(void, stub_0001ab9c, )
struct E { char p[240]; }; struct S { int x; void* v; int n; int y[3]; int z; }; extern S g_01436c98;
extern "C" int fn_0001eac4(int a) { int n = fn_00041b4c((int)a); if (g_01436c98.v) stub_0001ab9c(); g_01436c98.n = n; K k(6); u32 z = n * sizeof(E); void* p = Al(k, z); g_01436c98.v = p; if (!p) g_01436c98.n = 0; fn_00bc2f30(p, 0, z);  g_01436c98.z = 0; return 1; }
