extern "C" void stub_any();
// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
#include "wkc2.h"
template <class T_00af79bc> struct Ar_00af79bc { T_00af79bc* d; int n; int cap; T_00af79bc& operator[](int i) { return d[i]; } };
struct X_00af79bc { int z[4]; int k; int y[2]; u32* t; };
struct Y_00af79bc { int z[8]; u32 id; };
struct R_00af79bc { int z[6]; Y_00af79bc** t; };
struct P_00af79bc { int z[7]; R_00af79bc* r; int y[2]; X_00af79bc** t; };
struct V_00af79bc { virtual void v0(); virtual void v1(); virtual u64 go(u32); };
struct T_00af79bc { int z[2]; V_00af79bc* v; int y[5]; u64 m; int w; P_00af79bc* p; };
struct Q_00af79bc { int a; int b, c; R_00af79bc* r; };
static inline bool has(Q_00af79bc* q) { return q->r != 0; }
extern char stub_K1[];
extern char stub_K2[];
extern "C" void fn_00c61740(char*, char*);
extern "C" { static __attribute__((noinline)) int stub_00af6fc8(T_00af79bc* a, X_00af79bc* b, u32 c, Q_00af79bc* d) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a), "r"(b), "r"(c), "r"(d) : "memory"); return r; } }
extern "C" int fn_00af79bc(T_00af79bc* t, int i, int j, Q_00af79bc* q) { if (!q->a) fn_00c61740(stub_K1, stub_K2); X_00af79bc* x = t->p->t[i]; R_00af79bc* r = q->r ? (R_00af79bc*)q->r : t->p->r; u64 m = t->v->go(r->t[x->k]->id); if (!(m & t->m)) return stub_00af6fc8(t, x, x->t[j], q); return 0; }
// as .fn_00af79bc 00af79bc
