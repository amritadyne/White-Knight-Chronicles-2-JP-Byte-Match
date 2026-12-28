#include "wkc2.h"
struct E { char p[60]; u8 n; }; extern "C" void fn_00bc80a0(void*, int, u32);
extern "C" {
extern "C" void fn_00953854(int, E* e, E** l, u32 n, u16* c) { if (!e || !l || !c) return; if (e->n > *c) { fn_00bc80a0(l, 0, n * 4); *c = e->n; } for (u32 i = 0; i < n; i++) if (!l[i]) { l[i] = e; return; } }
}
