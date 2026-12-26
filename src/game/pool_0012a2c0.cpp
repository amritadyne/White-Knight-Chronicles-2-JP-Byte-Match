#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_01057b28(); void fn_01058788(int); void fn_01057c48(); void fn_01057ee8(); void fn_010586c8(); void fn_010585a8(); void fn_010579e8(int); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
template<class T> inline T* Nw(int t) { T* p = (T*)fn_0002baf8(sizeof(T), K(t)); if (p) new (p) T; return p; }
#define NW(T, t) Nw<T>(t)
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) Fv(K(t), p, n)
#define AL(t, n) Al(K(t), n)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct A { char p[4944]; void* a; int y; u32 z; void* b; int c, d; int h; };
extern "C" void fn_0012a2c0(A* a) { K k(5); fn_01057b28(); fn_01058788(a->h); if (a->b) { fn_0002b8ec(k, a->b, a->z); a->b = 0; } fn_01057c48(); fn_01057ee8(); fn_010586c8(); fn_010585a8(); if (a->a) { Fr(k, a->a, 0x20000); a->a = 0; } fn_010579e8(3); fn_010579e8(1); fn_010579e8(69); fn_010579e8(20); fn_010579e8(0); }
