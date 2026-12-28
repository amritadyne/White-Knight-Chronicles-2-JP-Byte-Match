#include "wkc2.h"
struct W { char p[376]; u32 h; }; struct S { u32 z; W w; }; extern "C" { extern const u16 g_008c0624_0[]; void fn_00bc8110(W*, u32, u32, int, int); void fn_00bc8680(W*, u32, u32, float); }
extern "C" {
extern const u16 g_008c0624_0[] = {2, 3, 0}; void fn_008c0624(S* s) { fn_00bc8110(&s->w, s->w.h, 1, 1, 1); fn_00bc8680(&s->w, s->w.h, 1, 1.0f); for (const u16* p = g_008c0624_0; *p; p++) { fn_00bc8110(&s->w, s->w.h, *p, 1, 1); fn_00bc8680(&s->w, s->w.h, *p, 0.0f); } }
}
