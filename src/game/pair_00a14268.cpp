#include "wkc2.h"
struct G { char p[3180]; int on; }; extern "C" { extern G g_00a14268_0; int fn_00a15334(int, void*, u32, u32*, u32, u32*); }
extern "C" {
extern "C" u32 fn_00a14268(int a, u32 b, u32* c, void* d, u32 e, u32* f) { if (g_00a14268_0.on != 1) return 5; if (a < 0 || !c || !d || !f) return 2; u32 x = 0; u32 y; *f = 0; int r = fn_00a15334(a, d, e, &x, b, &y); if (r && r != 0xcf0e && r != 0xcf27) return r; *c = y; *f = x; return 0; }
}
