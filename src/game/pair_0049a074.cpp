#include "wkc2.h"
enum ZE0_ { ZE0__a = 0, ZE0__b = 0xffffffffu };

extern "C" struct E { u32 a; void* id; u32 b; }; struct S { char p[20]; E* e; u32 z; u32 n; }; struct O { ZE0_ a; u32 b; }; struct B { char p[528]; }; extern "C" { extern char g_01429064[]; void fn_0003dd04(void*); void fn_0003f364(void*, void*, char*); u8 fn_0003dda0(void*, int); int fn_0049a074(S* s, O* o, int* n) { if (!s->e) { *n = 0; return -1; } int k = 0; for (u32 i = 0; i < s->n; i++) { if (s->e[i].id) { B b; fn_0003dd04(&b); fn_0003f364(&b, s->e[i].id, g_01429064); if (fn_0003dda0(&b, 0)) { E* e = &s->e[i]; o[k].b = e->a; o[k].a = (ZE0_)(e->b); k++; } } } *n = k; return 0; } }
