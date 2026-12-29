#include "wkc2.h"
struct E { void* a; }; struct S { char p[22]; u16 k22; u16* k24; u32 k28; int k32; u16 n() { return k22; } };
struct X { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void* v4(); virtual void v5(void*);  };
extern "C" static X* __attribute__((noinline, pure)) stub_003e447c(S* p0, u16 p1) { X* r; __asm__ ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static E* __attribute__((noinline, pure)) stub_003e4454(S* p0, u16 p1) { E* r; __asm__ ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" void fn_003eeb8c(S* s, void* a, void* b) { for (u16 i = 0; i < s->n(); i++) { if (s->k32 == 3) { E* e = stub_003e4454(s, s->k24[i]); if (e && e->a == a) e->a = b; } else { X* x = stub_003e447c(s, i); if (x && x->v4() == a) x->v5(b); } } }
