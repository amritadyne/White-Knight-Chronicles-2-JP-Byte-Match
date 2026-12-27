#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_000368d4(void*, int); }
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
struct I { char p[272]; int t; }; struct V { char p[24]; char a[28]; char b[28]; char q[8624]; void off(int x) { fn_000368d4(a, x); fn_000368d4(b, x); fn_000368d4(q, x); } };
struct A { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); I* i; char p[40]; V* v; V* w; };
extern "C" void fn_00330a5c(A* a) { K k(a->i->t); { void* p = Al(k, 8704); a->v = (V*)p; fn_00bc2f30(p, 0, 8704); fn_000368d4(a->v->a, 0); fn_000368d4(a->v->b, 0); fn_000368d4(a->v->q, 0); } { void* p = Al(k, 8704); a->w = (V*)p; fn_00bc2f30(p, 0, 8704); fn_000368d4(a->w->a, 0); fn_000368d4(a->w->b, 0); fn_000368d4(a->w->q, 0); } a->v4(); }
