#include "wkc2.h"
struct S { char pp[36]; void* p; char q[76]; int c, d; char r[76]; int b; char t[28]; u32 z : 6; bool f : 1; u32 y : 25; int k; }; extern "C" void fn_005f3eb4(void*, u32, int); extern "C" void fn_005f3d7c(void*, u32, int); extern "C" void fn_005f27cc(void*, u32, int); extern "C" void fn_005f25b8(void*, u32, int); 
extern "C" int fn_005e2ef8(S* s, int a, void* e, u32* k) { if (e) { switch (s->k) { case 1: fn_005f3eb4(s->p, k[1], 5); break; case 3: if (s->f) s->f = false; else fn_005f3d7c(s->p, k[1], 5); break; case 4: fn_005f27cc(s->p, k[1], 5); break; case 5: fn_005f25b8(s->p, k[1], 5); break; }
s->k = 0;
s->c = 0;
s->d = 0;
s->b = 0;
 } return 1; }
