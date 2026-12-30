// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct Mg { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void rm(u16 k, void* o); };
struct K3 { u16 a, b, c; char z[26]; K3* me() { return this; } }; static inline K3* pl(K3* p) { return p + 1; } static inline K3* pl2(K3& p) { return &p + 1; }
struct In { u8 n0, n1, sz; };
extern "C" { void cl3(void* e, K3& k, Mg* m, void* o) __asm__("cl3"); K3* rm3(void* e, void* k, Mg* m, void* o) __asm__("rm3"); }
void cl3(void* e, K3& k, Mg* m, void* o) { if (k.a != 0xffff) { m->rm(k.a, o); k.a = 0xffff; } if (k.b != 0xffff) { m->rm(k.b, o); k.b = 0xffff; } if (k.c != 0xffff) { m->rm(k.c, o); k.c = 0xffff; } }
// as .cl3 010147a8
K3* rm3(void* e, void* p, Mg* m, void* o) { K3& k = *(K3*)p; if (k.a != 0xffff) { m->rm(k.a, o); k.a = 0xffff; } if (k.b != 0xffff) { m->rm(k.b, o); k.b = 0xffff; } if (k.c != 0xffff) { m->rm(k.c, o); k.c = 0xffff; } return (K3*)((u32)&k + 32); }
// as .rm3 01014678
