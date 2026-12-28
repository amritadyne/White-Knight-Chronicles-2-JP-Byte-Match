#include "wkc2.h"
struct W { char p[404]; void* o; }; struct S { char p[32872]; char k[4]; }; extern "C" { void fn_0004dfc8(void*, void*, int, int, int); void fn_0004fe94(void*, void*, int, float); }
extern "C" {
extern "C" void fn_006f3be0(void* s, W* w, int k) { char* t = *(char**)((char*)s + 31872) + 1000; void* o = w->o; switch (k) { case 0: fn_0004dfc8(t, o, 533, 1, 1); fn_0004dfc8(t, o, 542, 1, 1); fn_0004fe94(t, o, 528, 0.6f); break; case 1: fn_0004fe94(t, o, 562, 0.6f); break; case 2: fn_0004fe94(t, o, 578, 0.6f); break; } }
}
