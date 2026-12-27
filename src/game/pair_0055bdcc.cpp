#include "wkc2.h"
#include "wkc2.h"
struct O { int z; u8 t; }; struct S { O* o; }; struct M { int z; u16 id; u8 k; char p[13]; int a, b, c, d[4]; }; struct Rs { int a, b; }; extern "C" void fn_00562b3c(void*, void*, void*, int);
extern "C" { static u16 __attribute__((noinline)) stub_00559934(S* p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
static inline void send(S* s, M* m) { Rs r; fn_00562b3c(&r, s->o, m, 1); }
extern "C" void fn_0055bdcc(S* s, u8 v) { M m; m.id = 14; m.k = s->o->t; m.a = stub_00559934(s); m.b = v; send(s, &m); }
