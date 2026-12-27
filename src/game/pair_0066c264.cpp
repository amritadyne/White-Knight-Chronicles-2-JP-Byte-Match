#include "wkc2.h"
#include "wkc2_vmath.h"
struct B { char p[404]; void* o; }; struct T { char p[4520]; float x, y; }; struct A { char p[36]; T* t; }; extern "C" { extern u16 g_011af924; void fn_0004fe48(B*, void*, u32); void fn_0004fbe4(B*, void*, u32, float, float, int); int fn_0004db50(B*, void*, u32); void fn_00050358(B*, void*, u32, s16, s16, float, int); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" void fn_0066c264(A* a, B* b, u32 c, bool d, float f) { T* t = a->t; void* o = b->o; float x = t->x, y = t->y; int s = d > 0 ? -1 : 1; fn_0004fe48(b, o, c); fn_0004fbe4(b, o, c, 1.0f, y * f, 8); int w = fn_0004db50(b, o, c); fn_00050358(b, o, c, (s16)(w - s * g_011af924), (s16)w, x * f, 4); }
