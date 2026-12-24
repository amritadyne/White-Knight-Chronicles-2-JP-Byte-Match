extern "C" void stub_any();
// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct X { int z[4]; int k; int y[2]; u32* t; };
struct Y { int z[8]; u32 id; };
struct R { int z[6]; Y** t; };
struct P { int z[7]; R* r; int y[2]; X** t; };
struct V { virtual void v0(); virtual void v1(); virtual u64 go(u32); };
struct T { int z[2]; V* v; int y[5]; u64 m; int w; P* p; };
struct Q { int a; int b, c; R* r; };
static inline bool has(Q* q) { return q->r != 0; }
extern char stub_K1[];
extern char stub_K2[];
extern "C" void fn_00c61740(char*, char*);
extern "C" { static __attribute__((noinline)) int stub_00af6fc8(T* a, X* b, u32 c, Q* d) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a), "r"(b), "r"(c), "r"(d) : "memory"); return r; } }
extern "C" int fn_00af79bc(T* t, int i, int j, Q* q) { if (!q->a) fn_00c61740(stub_K1, stub_K2); X* x = t->p->t[i]; R* r = q->r ? (R*)q->r : t->p->r; u64 m = t->v->go(r->t[x->k]->id); if (!(m & t->m)) return stub_00af6fc8(t, x, x->t[j], q); return 0; }
// as .fn_00af79bc 00af79bc
