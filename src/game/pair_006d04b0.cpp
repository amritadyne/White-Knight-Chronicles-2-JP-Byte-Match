#include "wkc2.h"
struct R { char nm[24]; u32 h; }; struct SS { char p[5008]; u32 st; char q[8060]; u8 b, c; u16 pp; s16 id; char q2[1358]; R r; }; extern "C" { void* fn_00bc2f30(void*, int, u32); int fn_00bc3120(char*, const char*, int); u32 fn_00bc2f00(const char*); int fn_00035700(u32); int fn_00035e88(const char*, char*); extern const char* g_006d04b0_0; }
extern "C" {
extern "C" int fn_006d04b0(SS* s) { char b[256]; s->b = 0; s->st = 1; s->c = 1; fn_00bc2f30(b, 0, 256); fn_00bc3120(b, g_006d04b0_0, s->id); __builtin_memcpy(b + fn_00bc2f00(b), ".jpg", 5); R* r = &s->r; if (r->h != -1) { if (fn_00035700(r->h) != 0) { if (r->h != -1) return 1; } } r->h = fn_00035e88(b, r->nm); return 1; }
}
