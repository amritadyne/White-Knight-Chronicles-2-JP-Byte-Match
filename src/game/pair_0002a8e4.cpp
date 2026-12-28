#include "wkc2.h"
struct S { u32 h[8]; char p[384]; u8 a, b, c, d; float f; }; struct G { char p[40]; float f; }; extern "C" { extern G g_0002a8e4_0; void fn_00bc2f30(void*, int, u32); }
extern "C" {
extern "C" void fn_0002a8e4(S* s, u8 n) { u8* p = &s->a; *p = 0; s->b = n; s->c = 0; s->f = g_0002a8e4_0.f; if (n <= 7) { u8 i = 7 - n; do { u32 m = 1 << i; i--; *p = m | (*p & ~m); } while (i != 255); } __builtin_memset(&s->h[0], 0, (char*)(&s->h[7] + 1) - (char*)&s->h[0]); fn_00bc2f30(s->p, 0, 384); }
}
