#include "wkc2.h"
extern "C" const float g_011af91c, g_011af920; struct T { char p[404]; void* r; }; extern "C" void fn_00bca2d0(void*, void*, int, int, float, int); extern "C" void fn_00bc95c0(void*, void*, int); extern "C" void fn_00bc8640(void*, void*, int, float, float, int); 
extern "C" void fn_00921598(void* s, T* t, int b) { void* r = t->r; fn_00bca2d0(t, r, 132, b, g_011af91c, 8); fn_00bc95c0(t, r, 132); fn_00bc8640(t, r, 132, 1.0f, g_011af920, 4); }
