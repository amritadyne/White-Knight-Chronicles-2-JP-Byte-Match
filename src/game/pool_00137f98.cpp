#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_010582e8(); void fn_0105a3e8(); void fn_010581a8(); void fn_01058228(void*); void fn_010582c8(); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
template<class T> inline T* Nw(int t) { T* p = (T*)fn_0002baf8(sizeof(T), K(t)); if (p) new (p) T; return p; }
#define NW(T, t) Nw<T>(t)
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(K(t), p, n)
#define AL(t, n) Al(K(t), n)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
#define X(p, n) fn_0002b8ec(k, p, n) 
struct Z { void* g; u32 n; void clr() { g = 0; n = 0; } }; struct G { char p[1596]; u32 n; }; extern G g_01414cb0; struct A { char p[432]; void* a; char q[172]; void* b; void* c; void* d; void* e; void* f; Z z; };
inline void F1(K& k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
extern "C" void fn_00137f98(A* a) { K k(5); if (a->b) { X(a->b, 0x60000); a->b = 0; } if (a->a) { X(a->a, g_01414cb0.n); a->a = 0; } fn_010582e8(); if (a->z.g) { X(a->z.g, a->z.n); { Z* z = &a->z; z->g = 0; z->n = 0; } } fn_0105a3e8(); if (a->f) { X(a->f, 0x50000); a->f = 0; } fn_010581a8(); if (a->e) { X(a->e, 0x20000); a->e = 0; } if (a->c) { fn_01058228(a->c); a->c = 0; } if (a->d) { fn_010582c8(); X(a->d, 30720); a->d = 0; } }
