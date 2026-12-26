#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_006991f4(void*); void fn_006912bc(void*); u32 fn_00043300(void*, void*); struct W* fn_00043548(void*, int); void fn_000436f8(void*, void*); void fn_0004369c(void*, void*, int); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
template<class T> inline T* Nw(int t) { T* p = (T*)fn_0002baf8(sizeof(T), K(t)); if (p) new (p) T; return p; }
#define NW(T, t) Nw<T>(t)
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) Fr(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct A; struct N { char r[44]; u32 h; char p[112]; A* o; char q[412]; N() { fn_006991f4(this); } }; struct M { char p[36]; u32 h; char q[216]; A* o; char s[80]; M() { fn_006912bc(this); } }; struct W { int a; void* v; };
struct A { char p[272]; char l[4016]; N* n; M* m; char q[72]; u32 h, i; };
extern "C" int fn_0068b9dc(A* a) { a->n = NW(N, 14); a->n->o = a; a->m = NW(M, 14); a->m->o = a; a->h = fn_00043300(a->l, a->n); a->n->h = a->h; a->i = fn_00043300(a->l, a->m); a->m->h = a->i; W* p = fn_00043548(a->l, a->h); W* q = fn_00043548(a->l, a->i); if (p && p->v) { fn_000436f8(a->l, p->v); fn_0004369c(a->l, p->v, 0); } if (q && q->v) fn_0004369c(a->l, q->v, 0); return 0; }
