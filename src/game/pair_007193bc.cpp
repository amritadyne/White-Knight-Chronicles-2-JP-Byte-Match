#include "wkc2.h"
struct N { int z; u16 n; }; struct S { char q[44]; u32 p; char r[190]; u8 a, b; }; extern "C" N* fn_006ab978(u32); extern "C" N* fn_006ab988(u32); 
extern "C" void fn_007193bc(S* s) { if (!s->a) { if (fn_006ab978(s->p)->n == 0) s->a = 1; } if (!s->b) { if (fn_006ab988(s->p)->n == 0) s->b = 1; } }
