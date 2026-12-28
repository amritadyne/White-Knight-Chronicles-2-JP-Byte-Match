#include "wkc2.h"
struct H { u32 z[3]; u32 n:14; u32 b:18; u16 a, c, d; }; struct Q { u32 b; u32* a; }; struct R { u32 z; Q b; }; struct S2 { char p[8]; char q[220]; R* f; }; extern "C" { H* fn_00bded8c(void*) __attribute__((pure)); void* fn_00bc2f30(void*, int, u32); void fn_00bc5a60(u32, void*, void*, void*, void*); }
extern "C" {
extern "C" static inline u32 ad(const Q* q) { return *q->a + q->b; } void fn_001ac0d8(S2* s, void* k) { u32 b = ad(&s->f->b); H* h = fn_00bded8c(s->q); __typeof__((char*)h) hq1_ = (char*)h; fn_00bc2f30(hq1_ + h->d, 255, h->n); fn_00bc5a60(b, (char*)h + h->a, (char*)h + h->c, (char*)h + h->d, k); }
}
