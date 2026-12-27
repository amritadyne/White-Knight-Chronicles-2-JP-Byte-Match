#include "wkc2.h"
#include "wkc2.h"
struct E { u32 k; char z[13720]; }; struct T { char z[13616]; E e[6]; }; struct S { int z; T* t; };
extern "C" { static u32 __attribute__((noinline)) stub_003faa44(u16 p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" E* fn_003faa64(S* s, u32 k) { if (!k) return 0; T* t = s->t; if (!t) return 0; if (k == stub_003faa44(6)) k = stub_003faa44(4); for (u32 i = 0; i < 6; i++) if (t->e[i].k == k) return &t->e[i]; return 0; }
