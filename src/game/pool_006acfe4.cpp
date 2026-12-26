#include "wkc2.h"
struct K { u32 a, b, c; };
extern "C" { K fn_0002b48c(int); void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32);  }
inline void* operator new(__SIZE_TYPE__ n, int t) throw() { return fn_0002baf8(n, fn_0002b48c(t)); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(fn_0002b48c(t), p, n)
#define AL(t, n) fn_0002b9a0(fn_0002b48c(t), n, 0)
#define NW(t) new (t)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct E { char p[64]; void clear() { fn_00bc2f30(this, 0, 64); } E() { fn_00bc2f30(this, 0, 64); } }; struct A { char p[14240]; E* e; u16 n; };
extern "C" void fn_006acfe4(A* a, u16 n) { a->n = n; a->e = (E*)AL(17, a->n * sizeof(E)); E* e = a->e; for (int i = 0; i < a->n; i++, e++) fn_00bc2f30(e, 0, sizeof *e); }
