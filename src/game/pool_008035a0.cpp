#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_008084fc(void*); void fn_00808768(void*); void fn_00808a90(void*); int fn_00043300(void*, void*); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
#define NW(T, t) new (fn_0002baf8(sizeof(T), K(t))) T
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) Fr(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct A; struct N { char p[11412]; A* o; char q[856]; N() { fn_008084fc(this); } }; struct M { char p[6372]; A* o; char q[28]; M() { fn_00808768(this); } }; struct O { char p[9412]; A* o; char q[88]; O() { fn_00808a90(this); } };
struct A { char p[280]; char l[4056]; N* n; M* m; O* o; int h, i, j; int k; char q[50]; u8 on; };
extern "C" int fn_008035a0(A* a) { a->n = NW(N, 14); a->n->o = a; a->m = NW(M, 14); a->m->o = a; a->o = NW(O, 14); a->o->o = a; a->h = fn_00043300(a->l, a->n); a->i = fn_00043300(a->l, a->m); a->j = fn_00043300(a->l, a->o); a->k = a->h; a->on = 1; return 0; }
