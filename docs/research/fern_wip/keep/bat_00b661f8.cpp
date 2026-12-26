#include "wkc2.h"
typedef __attribute__((altivec(vector__))) float V4;
struct M4 { V4 v[4]; };
struct E { char* d; u32 i; }; struct Ar { s8 c; int n; E* p; E* b() { return p; } E* e() { return n + p; } };
struct H { int x[5]; char* m; }; struct T { int x[2]; H* h; u8 z; Ar a; };
void f(T* t) { Ar& A = t->a; for (E* e = A.b(), *z = A.e(); e != z; e++) { M4* o = (M4*)(e->d + 32); const M4& m = *(M4*)(t->h->m + 64 * e->i); V4 d = m.v[3], b = m.v[1], c = m.v[2], a = m.v[0]; o->v[3] = d; o->v[1] = b; o->v[2] = c; o->v[0] = a; } }
// as ._Z1fP1T 00b661f8
