#include "wkc2.h"
struct G { u32 a, b; }; extern "C" { extern G g_00980dc4_0; u8* fn_00b2e4dc(int, int); void fn_00b2e380(void*, u32); } struct S { u32 a; u8* b; };
extern "C" {
extern "C" void fn_00980dc4(S* s) { g_00980dc4_0.b = 0; u8* p = fn_00b2e4dc(1, 8); if (p) { *p = 0; u32 a = s->a; if (s->b) if (a) fn_00b2e380(s->b, (u32)a); s->b = p; s->a = 1; } }
}
