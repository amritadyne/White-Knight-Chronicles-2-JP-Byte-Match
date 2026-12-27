#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0080e9a4(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } struct E { int z; E* nx; int y[4]; }; struct S { char p[60]; E e[256]; char q[4]; E* h; char r[232]; s16 n; };
extern "C" E* fn_0080ebd8(S* s) { E* r = 0; if (s->n <= 255) r = &s->e[s->n++]; else if (s->h) { r = s->h; s->h = r->nx; stub_0080e9a4(r); } return r; }
