#include "wkc2.h"
struct G { u32 z; u32 k; void fx() { if (k - 1 > 0xfffffffdu) k = 1; } }; struct Tt { char p[48]; u32 k; }; struct R { char p[164]; void* m; }; extern "C" { extern G g_00942b6c_0; extern R* g_00942b6c_1; void* fn_00bcb960(void*); int fn_0093ce20(void*); Tt* fn_0093cfe4(void*, int); }
extern "C" {
extern "C" u32 fn_00942b6c() { g_00942b6c_0.fx(); void* l = fn_00bcb960(g_00942b6c_1->m); if (l) { for (;;) { int n = fn_0093ce20(l); int i; for (i = 0; i < n; i++) if (fn_0093cfe4(l, i)->k == g_00942b6c_0.k) break; if (i >= n) break; g_00942b6c_0.k++; g_00942b6c_0.fx(); } } return g_00942b6c_0.k; }
}
