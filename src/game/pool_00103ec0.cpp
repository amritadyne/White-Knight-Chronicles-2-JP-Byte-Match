#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_00153df8(void*); void fn_00be6fc4(void*, K, void*); void fn_00149b7c(void*); void fn_00be706c(void*, K, void*); void fn_00125e58(void*); void fn_00be7114(void*, K, void*); void fn_000f3e54(); void fn_00032870(void*); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
template<class T> inline T* Nw(const K& k) { T* p = (T*)fn_0002baf8(sizeof(T), k); if (p) new (p) T; return p; }
#define NW(T, t) Nw<T>(K(t))
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) Fv(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct S { char p[1076]; char m[160]; void* v; }; extern S g_014a6300;
struct A { char p[840080]; void* v; char q[15924]; void* a; void* b; void* c; K k; };
extern "C" void fn_00103ec0(A* a) { if (a->v) { fn_0002b8ec(a->k, a->v, 51200); a->v = 0; } if (a->c) { fn_00153df8(a->c); fn_00be6fc4(a->c, K(5), a->c); a->c = 0; } if (a->a) { fn_00149b7c(a->a); fn_00be706c(a->a, K(5), a->a); a->a = 0; } if (a->b) { fn_00125e58(a->b); fn_00be7114(a->b, K(5), a->b); a->b = 0; } if (g_014a6300.v) { fn_000f3e54(); fn_00032870(g_014a6300.m); Fr(a->k, g_014a6300.v, 0); g_014a6300.v = 0; } }
