#include "wkc2.h"
struct T { char x, y; char z[2]; float a; u16 b; float c; u32 d, e, f; float g, h, i; u32 m; };
extern "C" { T g_01509e20; extern float g_011af920, g_011af91c, g_011af910, g_011af8d4, g_011af8d0; extern u16 g_011af924; extern char g_011aff30[]; extern char g_011ea708[]; void fn_00bc2ea0(void*); void fn_00bc2eb0(void*); u32 fn_000769b4(void*, const char*, int, int, int, int); void fn_00bc2ec0(void*); void fn_00bc2ed0(void*);
static inline void ct(T* t) { fn_00bc2ea0(&t->x); fn_00bc2eb0(&t->y); t->a = g_011af920; t->b = g_011af924; t->c = g_011af91c; t->d = 0xfff5b2ffu; t->e = 0xf0ed83ffu; t->f = 0xffe67dffu; t->g = g_011af910; t->h = g_011af8d4; t->i = g_011af8d0; t->m = fn_000769b4(g_011aff30, g_011ea708, 0, -1, 0, 0); } static inline void dt(T* t) { fn_00bc2ec0(&t->y); fn_00bc2ed0(&t->x); }
extern "C" void fn_0072dbd8(int a, int b) { if (a == 1 && b == 65535) ct(&g_01509e20); if (a == 0 && b == 65535) dt(&g_01509e20); } }
