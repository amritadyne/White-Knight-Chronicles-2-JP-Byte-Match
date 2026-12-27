#include "wkc2.h"
extern "C" void fn_00bc8a50(u32); struct S { char p[4420]; int a[2]; int b[2]; void go(int i) { if (a[i] == 1) { fn_00bc8a50(b[i]); b[i] = -1; a[i] = 0; } } }; 
extern "C" void fn_008dec1c(S* s) { if (s->a[0] == 1) { fn_00bc8a50(s->b[0]); s->b[0] = -1; s->a[0] = 0; } if (s->a[1] == 1) { fn_00bc8a50(s->b[1]); s->b[1] = -1; s->a[1] = 0; } }
