extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bcdf80(void*, int, u32);
#define SY __asm__ volatile ("lwsync" : : : "memory");
struct H_00b3f650 { int x[3]; u32 n; int k; char z[7]; u8 c; }; struct S_00b3f650 { H_00b3f650* h; u32* p; };
void f_00b3f650(S_00b3f650* s, void* d) { if (!s->h->k) { SY if (s->p) { volatile u32 v = *s->p; SY } } fn_00bcdf80(d, s->h->c, s->h->n); s->h = 0; s->p = 0; }
// as ._Z10f_00b3f650P10S_00b3f650Pv 00b3f650
