#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" struct A { char p[6048]; u64 b : 1, r : 63; int a, c, d; }; struct G { void* m; char p[28]; void* w; char q[84]; A* a; }; struct H { char p[128]; void* x; }; extern G* g_003450b8_0; extern int g_003450b8_1; extern H* g_003450b8_2; extern "C" { u8 fn_0054d808(); void fn_00bc5340(A*); void fn_00652bd8(void*, int); void fn_00bc53f0(int); void fn_000c09dc(void*, int, int, int, int, int); u8 fn_000ff144(void*); u8 fn_000ff054(void*); } extern "C" int fn_003450b8() { u8 c = fn_0054d808(); A* a = g_003450b8_0->a; if (a) { a->d = 0; a->a = 0; a->c = 0; g_003450b8_1 = 0; a->b = 0; fn_00bc5340(a); } if (g_003450b8_0->w) fn_00652bd8(g_003450b8_0->w, 2); fn_00bc53f0(0); void* x = g_003450b8_2->x; fn_000c09dc(g_003450b8_0->m, 2, 10304, 0, 0, 5); if (c) return NO(fn_000ff144(x) == 0); return NO(fn_000ff054(x) == 0); }
