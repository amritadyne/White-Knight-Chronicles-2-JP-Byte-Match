#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_00c3ddc4(void*, K, void*); void fn_00c3dd04(void*, K, void*); void fn_00c3dc44(void*, K, void*); void fn_00c3db84(void*, K, void*); void fn_00c3dac4(void*, K, void*); void fn_0069f5bc(void*, void*); void fn_00066af4(void*, int); void fn_000c0304(void*); void fn_000460cc(void*); void fn_00035ad4(u32); void fn_000340b4(void*, int); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
#define NW(T, t) new (fn_0002baf8(sizeof(T), K(t))) T
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(K(t), p, n)
#define AL(t, n) Al(K(t), n)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct G { char p[112]; void* v; }; extern G* g_014a54b8;
struct A { char p[272]; char l[4008]; char m[40]; int st; char r[12]; void* a; void* b; void* c; void* d; void* e; char s[28]; u32 x, y; };
extern "C" int fn_0069dde0(A* a) { if (a->st == 1) { fn_00035ad4(a->x); fn_00035ad4(a->y); a->x = -1; a->y = -1; } fn_000c0304(a); fn_000340b4(a->m, 1); if (a->a) { fn_00c3ddc4(a->a, K(27), a->a); a->a = 0; } if (a->b) { fn_00c3dd04(a->b, K(27), a->b); a->b = 0; } if (a->c) { fn_00c3dc44(a->c, K(27), a->c); a->c = 0; } if (a->d) { fn_00c3db84(a->d, K(27), a->d); a->d = 0; } if (a->e) { fn_0069f5bc(a->e, a->l); fn_00c3dac4(a->e, K(27), a->e); a->e = 0; } if (g_014a54b8->v) fn_00066af4(g_014a54b8->v, 7); fn_000460cc(a->l); return 0; }
