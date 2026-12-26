#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { int fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_003345b4(void*); void fn_00c1d25c(void*, K, void*); void fn_00c1d31c(void*, K, void*); void fn_000c0304(void*); }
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
struct N; inline void Dm(N*& p, const K& k) { fn_00c1d31c(p, k, p); }
struct M { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); }; inline void Dl(M*& p, const K& k) { fn_00c1d25c(p, k, p); }
struct A { char p[272]; int t; char q[56]; M* m[8]; u32 n; char r[140]; N* w; };
extern "C" void fn_002f1fc4(A* a) { for (u32 i = 0; i < a->n; i++) { M* m = a->m[i]; if (m) { m->v3(); fn_00c1d25c(m, K(a->t), m); a->m[i] = 0; } } a->n = 0; if (a->w) { fn_003345b4(a->w); fn_00c1d31c(a->w, K(a->t), a->w); a->w = 0; } fn_000c0304(a); }
