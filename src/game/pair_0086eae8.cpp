#include "wkc2.h"
struct T { u32 m; char y0[132]; char x, y; char z[2]; float a; u16 b; float c; u32 d, e, f; float g, h, i; };
extern "C" { T g_0150b790; extern float g_011af920, g_011af91c, g_011af910, g_011af8d4, g_011af8d0; extern u16 g_011af924; extern char g_011aff30[]; extern char g_011f4d30[]; void fn_00bc8050(void*); void fn_00bc8060(void*); u32 fn_00bc86f0(void*, const char*, int, int, int, int); void fn_00bc8070(void*); void fn_00bc8080(void*);
static inline void ct(T* t) { fn_00bc8050(&t->x); fn_00bc8060(&t->y); t->a = g_011af920; t->b = g_011af924; t->c = g_011af91c; t->d = 0xfff5b2ffu; t->e = 0xf0ed83ffu; t->f = 0xffe67dffu; t->g = g_011af910; t->h = g_011af8d4; t->i = g_011af8d0; t->m = fn_00bc86f0(g_011aff30, g_011f4d30, 0, -1, 0, 0); } static inline void dt(T* t) { fn_00bc8070(&t->y); fn_00bc8080(&t->x); }
extern "C" void fn_0086eae8(int a, int b) { if (a == 1 && b == 65535) ct(&g_0150b790); if (a == 0 && b == 65535) dt(&g_0150b790); } }
