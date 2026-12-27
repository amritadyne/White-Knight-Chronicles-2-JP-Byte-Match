#include "wkc2.h"
#include "wkc2.h"
struct E { char z[8]; u8 f; char z1[11]; }; struct S { char z[28]; E* e; }; struct T { char z[6]; u16 m; };
extern "C" { static T* __attribute__((noinline)) stub_00370b00(S* p0, E* p1) { T* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" s16 fn_00370b44(S* s, int m) { E* e = s->e; s16 c = 0; for (s16 i = 0; i != 512; i++, e++) if (e->f & 1) { T* t = stub_00370b00(s, e); if (t->m & m) c++; } return c; }
