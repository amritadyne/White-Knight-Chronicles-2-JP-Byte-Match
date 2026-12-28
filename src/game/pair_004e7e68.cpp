#include "wkc2.h"
struct R { char p[44]; char* t; }; struct M { char p[23556]; u8 a; char q[131]; u8 b; }; struct G { char p[120]; M* m; }; struct K { u32 z; void* p; }; extern "C" { extern G* g_004e7e68_0; extern R* g_004e7e68_1; extern K* g_004e7e68_2; bool fn_0001cb64(M*); void fn_004dfe04(void*); int fn_000358a0(void*); void fn_0003fab4(void*, int); }
extern "C" {
extern "C" int fn_004e7e68(void* s) { M* m = g_004e7e68_0->m; bool r = true; if (!m->a || m->b || fn_0001cb64(m)) r = false; char* t = g_004e7e68_1->t; if (!t) return 0; fn_004dfe04(t + 1444); if (!fn_000358a0(g_004e7e68_2->p) && r) fn_0003fab4(s, 1); else fn_0003fab4(s, 0); return 1; }
}
