#include "wkc2.h"
extern "C" void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc2f30");
#define fn_00bc2f30(a, b, c) memset((void*)(a), (int)(b), (__SIZE_TYPE__)(c))
struct D { char p[8]; float f; char q[7]; u8 k; char r[56]; u32 v; u32 w; char u[28]; }; struct H { u32 z[3]; void* h; }; extern "C" { u8 fn_00576ce4(void*, u8, int); void fn_0057071c(void*, u32);   }
extern "C" {
extern "C" void fn_00583374(H* s, D** p) { u32 b = (*p)->w, a = (u32)(*p)->v; void* h = s->h; if ((*p)->k == 0) { if (fn_00576ce4(s->h, b, 2)) { D* d = *p; d->f = 0; d->k = 10; } if ((*p)->f > 10.0f) fn_00bc2f30(*p, 0, 112); } else { fn_0057071c(s->h, a); fn_00bc2f30(*p, 0, 112); } }
}
