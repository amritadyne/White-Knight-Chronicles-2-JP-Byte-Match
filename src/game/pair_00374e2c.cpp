#include "wkc2.h"
struct Q { char p[264]; void* h; }; struct BB { u32 z[2]; Q* q; }; struct GG { char p[108]; BB* r; }; extern "C" { extern GG* g_00374e2c_0; u32 fn_00039e24(u32); u8 fn_003db554(void*, u32); int fn_00039ba4(u32); void fn_0003b008(void*, int); }
extern "C" {
extern "C" void fn_00374e2c(void* s, int a, u32* p) { u8 f = fn_003db554(g_00374e2c_0->r->q->h, fn_00039e24(p[0])); u8 k = fn_00039ba4(p[1]); if (k == 3) k = 4; if ((f & 64) != 0 && (f & k) == 0) fn_0003b008(s, 0); else fn_0003b008(s, 1); }
}
