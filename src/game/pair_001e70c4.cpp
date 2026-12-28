#include "wkc2.h"
struct C2 { u32 a, b; }; struct E { u32 a, b, c; }; struct M { char p[8976]; E e[8]; u8 n; }; struct G { char p[60]; M* m; };
extern "C" { extern G* g_001e70c4_0; extern char g_001e70c4_9[]; const char* fn_00041bd0(C2*); u32 fn_000769b4(const char*, const char*, int, int, int, int); }
extern "C" { int fn_001e70c4(C2* s, int n) { if (n <= 1) return 1; M* m = g_001e70c4_0->m; if (m->n > 7) return 1; const char* a = fn_00041bd0(s++); const char* b = fn_00041bd0(s++); E* e = &m->e[m->n]; e->a = fn_000769b4(g_001e70c4_9, a, 0, -1, 0, 0); e->b = fn_000769b4(g_001e70c4_9, b, 0, -1, 0, 0); if (n != 2) e->b = fn_000769b4(g_001e70c4_9, fn_00041bd0(s), 0, -1, 0, 0); m->n++; return 0; } }
