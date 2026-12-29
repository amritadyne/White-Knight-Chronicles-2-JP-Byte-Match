#include "wkc2.h"
extern "C" { extern bool g_00106168_0, g_00106168_1, g_00106168_2; }extern "C" { struct M { char p[276]; u16 k; }; struct Q { M* m; char p[80]; void* q; }; extern Q* g_00106168_3; struct W { char p[132]; void* s; }; extern W* g_00106168_4; int fn_0012785c(void*); void fn_008161b8(void*, float); }
extern "C" {
void fn_00106168() { if (g_00106168_0) return; if (!g_00106168_1) return; if (!g_00106168_2) return; M* m = (M*)g_00106168_3->m; if (!m) return; int k = m->k; if (k == 321 || k == 203) return; if (g_00106168_4->s && fn_0012785c(g_00106168_4->s)) fn_008161b8(g_00106168_3->q, 0.1f); }
}
