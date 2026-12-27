#include "wkc2.h"

extern char* g_014fae3c; struct E { void* k; union { u32 w; struct { bool a : 1; bool b : 1; bool c : 1; bool d : 1; u32 z : 28; }; struct { u32 m : 4; u32 y : 28; }; }; }; struct S { char p[16]; E e[31]; }; extern "C" void fn_00987f28(void*, void*, int); extern "C" u8 fn_00980c68(void*, void*); extern "C" u8 fn_00982230(void*, void*); 
extern "C" int fn_0096054c(S* s) { void* o = FIELD(char*, g_014fae3c, 20); E* e = s->e; for (int i = 0; i < 31; i++, e++) { if (void* k = e->k) { if (e->c) { if (e->d) { fn_00987f28(o, k, 0); e->k = 0; e->m = 0; } } else if (e->a) { if (!e->b && fn_00982230(o, k)) { e->c = true; e->b = true; } } else if (fn_00980c68(o, k)) e->a = true; } } return 1; }
