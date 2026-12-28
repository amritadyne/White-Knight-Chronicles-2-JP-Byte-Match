#include "wkc2.h"
extern "C" { int fn_00035700(u32); void fn_00035734(u32, const char**, u32*); } struct Q { u32 z[6]; int h; bool ok() { return h != -1 && fn_00035700(h) == 6; } }; struct S { char p[14408]; Q q; };
extern "C" {
extern "C" const char* fn_006c9714(S* s, u32* n) { Q* q = &s->q; u32 z; const char* p; if (n) *n = 0; if (!q->ok()) return 0; if (n) { p = 0; fn_00035734(q->h, &p, &z); *n = z; } p = 0; fn_00035734(q->h, &p, &z); return p; }
}
