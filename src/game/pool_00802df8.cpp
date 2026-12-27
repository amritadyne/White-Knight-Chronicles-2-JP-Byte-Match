#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_00c41a4c(void*, K, void*); void fn_00c4198c(void*, K, void*); void fn_00c418cc(void*, K, void*); void fn_000c0304(void*); void fn_000460cc(void*); void fn_00035ad4(u32); void fn_000340b4(void*, int); }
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
struct GG { char p[24]; u32 t; }; extern GG g_011af778;
struct A { char p[272]; void* v; s16 n; char q[2]; char l[4008]; char m[40]; int st; char r[4]; void* a; void* b; void* c; char s[28]; u32 x; char w[32]; u16 z; };
extern "C" int fn_00802df8(A* a) { if (a->st == 1) { fn_00035ad4(a->x); a->x = -1; } fn_000c0304(a); if (a->st == 2) { FR(g_011af778.t, a->v, a->z * 4); a->n = 0; fn_000340b4(a->m, 1); } if (a->a) { fn_00c41a4c(a->a, K(14), a->a); a->a = 0; } if (a->b) { fn_00c4198c(a->b, K(14), a->b); a->b = 0; } if (a->c) { fn_00c418cc(a->c, K(14), a->c); a->c = 0; } fn_000460cc(a->l); return 0; }
