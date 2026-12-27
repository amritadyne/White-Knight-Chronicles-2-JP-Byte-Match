#include "wkc2.h"
struct T { char p[404]; void* r; }; extern "C" void fn_00bc89e0(void*, void*, u32); struct S { char p[116]; u32 k; char q[64]; u32 f : 1, g : 31; void up(void* t, void* r) { if (f) { for (u32 i = 0; i < 2; i++) fn_00bc89e0(t, r, k + i); f = 0; } } }; 
extern "C" void fn_00880ce0(S* s, T* t) { s->up(t, t->r); }
