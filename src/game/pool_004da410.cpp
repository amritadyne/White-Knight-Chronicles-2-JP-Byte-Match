#include "wkc2.h"
struct K { u32 a, b, c; };
extern "C" { K fn_0002b48c(int); void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_000c3668(void); void fn_000d9970(void*); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
template<class T> inline T* Nw(int t) { T* p = (T*)fn_0002baf8(sizeof(T), fn_0002b48c(t)); if (p) new (p) T; return p; }
#define NW(T, t) Nw<T>(t)
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) Fv(fn_0002b48c(t), p, n)
#define AL(t, n) fn_0002b9a0(fn_0002b48c(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }

struct N { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(void*, void*, int); char p[272]; N(); }; 
struct NN { char p[276]; NN() { fn_000d9970(this); } void init() { fn_000d9970(this); } }; struct A { int a, b; N* n; };
extern "C" void fn_004da410(A* a, void* b, void* c) { fn_000c3668(); a->n = (N*)NW(NN, 24); a->n->v7(b, c, 0); }
