#include "wkc2.h"
struct S { char p1[36]; void* p; char q[152]; bool a : 1; u32 z : 1; bool b : 1; u32 y : 29; }; extern "C" u8 fn_000438ac(void*, void*); extern "C" void fn_0069eb40(void*); extern "C" void fn_0069eba8(void*); 
extern "C" int fn_0069fb10(S* s, int a, void* p) { if (p) { if (!fn_000438ac(p, s)) { if (!s->b) return 4; } else { if (s->a) fn_0069eb40(s->p); else fn_0069eba8(s->p); s->b = true; } } return 3; }
