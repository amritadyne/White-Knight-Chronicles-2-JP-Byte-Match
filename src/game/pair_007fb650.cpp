#include "wkc2.h"
#include "wkc2.h"
struct E { char z[42]; s16 p, z1, q; char z2[8]; s16 y, a, x, b; char z3[8]; u8 on; char z4[3]; }; extern "C" void fn_00046278(E*);
struct S { S() {} char p0[416]; void* h; E e; };
extern "C" { u8 fn_007e5a40(void*); u8 fn_007e5a80(void*); }
extern "C" int fn_007fb650(S* s) { fn_00046278(&s->e); s->e.a = 5; s->e.p = 5; __typeof__(fn_007e5a40(s->h)) x_0 = fn_007e5a40(s->h); if (x_0) if (!fn_007e5a80(s->h)) { s->e.a = 4; s->e.p = 4;} s->e.on = 0; return 1;}
