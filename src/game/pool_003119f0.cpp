#include "wkc2.h"
struct K { u32 a, b, c; K(int); };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32);  }
inline void* operator new(__SIZE_TYPE__ n, u32 p) throw() { return (void*)p; }
#define NW(T, t) new ((u32)fn_0002baf8(sizeof(T), K(t))) T
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
L(void, stub_003119b0, void*)
struct A { char p[268]; void* v; char q[132]; char z[132]; u16 n; s16 t; void clear() { fn_00bc2f30(z, 0, sizeof z); } };
extern "C" void fn_003119f0(A* a) { if (a->v) { FR(a->t, a->v, a->n * 32); a->v = 0; } fn_00bc2f30(a->z, 0, 132); stub_003119b0(a); }
