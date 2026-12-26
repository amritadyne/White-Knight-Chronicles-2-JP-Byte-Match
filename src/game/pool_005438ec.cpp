#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void* fn_0002ba04(u32, K); void* fn_00bc2ee0(void*, const void*, u32); }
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
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
L(void, stub_0054256c, void*) L(int, stub_00541ccc, void*) L(u32, stub_00541cdc, void*) L(void, stub_00542114, void*) L(void, stub_00542e20, void*, int)
struct A { void* v; u32 n; int x; int* w; u32 m; };
extern "C" int fn_005438ec(A* a, const int* p, u32 n) { stub_0054256c(a); if (*p != 272) return 1; a->v = fn_0002ba04(n, K(9)); if (!a->v) return 1; a->n = n; fn_00bc2ee0(a->v, p, n); a->x = stub_00541ccc(a); u32 m = stub_00541cdc(a); a->m = m;  int* w = (int*)fn_0002ba04(m * 4, K(9)); a->w = w; if (!w) { stub_0054256c(a); return 1; } fn_00bc2f30(w, 0, a->m * 4); stub_00542114(a); stub_00542e20(a, 1); return 0; }
