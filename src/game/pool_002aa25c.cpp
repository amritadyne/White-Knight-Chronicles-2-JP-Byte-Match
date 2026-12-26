#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void* fn_0002ba04(u32, K); }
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
L(void, stub_002a97d4, void*)
struct E { char p[32]; void init() { stub_002a97d4(this); } }; struct S { int x, y; E* e; int n; char p[8]; int t; char q[264]; int z; }; extern S* g_014e17a8;
template<class T> inline T* Na(int n, int t) { T* p = (T*)fn_0002ba04(n * sizeof(T), K(t)); T* r = 0; if (p) { r = p; for (int i = 0; i != n; i++) p[i].init(); } return r; }
extern "C" int fn_002aa25c(int a) { int n = fn_00041b4c(a); S* s = g_014e17a8; s->n = n; s->e = Na<E>(n, s->t); g_014e17a8->z = 0; return 1; }
