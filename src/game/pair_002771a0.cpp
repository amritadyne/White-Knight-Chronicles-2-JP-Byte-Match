#include "wkc2.h"
struct E { char p[16]; u8 a : 1; bool f : 1; u8 b : 6; char q[579]; char y[4]; char z[4]; char x[124]; }; struct M { char p[288]; E e[40]; };
extern M* g_014dcb38; extern "C" int fn_00bc60e0(void*); extern "C" u32 fn_00bc60f0(void*, int); extern "C" u8 fn_0055b318(void*); 
extern "C" E* fn_002771a0(void* s) { if (fn_00bc60e0(s) > 0) { u32 k = fn_00bc60f0(s, 0); if (k < 40) { E* e = &g_014dcb38->e[k]; if (e->f) return e; if (fn_0055b318(e->x) && *(void**)e->y) return e; } } return 0; }
