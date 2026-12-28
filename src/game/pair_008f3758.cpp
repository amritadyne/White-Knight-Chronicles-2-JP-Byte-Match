#include "wkc2.h"
struct V3 { u32 x, y, z; }; struct S { char p[272]; char o[4008]; int st, a4284; char b[52]; u32 h; void* x; }; struct G { char p[112]; void* m; }; extern "C" { extern G* g_008f3758_0; void fn_00bc8a50(u32); void fn_008f45a0(void*, void*); void fn_00bc8ff0(void*, int); V3 fn_00bc8a30(int); void fn_00c44ea4(void*, V3, void*); void fn_00bc8a40(void*); void fn_00bc8fe0(void*, int); }
extern "C" {
extern "C" int fn_008f3758(S* s) { if (s->st == 1) { fn_00bc8a50(s->h); s->h = -1; } if (s->x) fn_008f45a0(s->x, s->o); void* m = g_008f3758_0->m; if (m) fn_00bc8ff0(m, 1); if (s->x) { fn_00c44ea4(s->x, fn_00bc8a30(14), s->x); s->x = 0; } fn_00bc8a40(s->o); fn_00bc8fe0(s->b, 1); s->a4284 = 0; return 0; }
}
