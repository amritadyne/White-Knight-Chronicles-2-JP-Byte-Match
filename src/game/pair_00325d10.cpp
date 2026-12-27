#include "wkc2.h"

#include "wkc2_vmath.h"
struct T { char p[264]; u32 h; char q[28]; void* o; }; struct R { int a, b; T* q; }; struct G { char p[108]; R* r; }; extern "C" { extern G* g_014a54b8; bool fn_00415e58(void*); float fn_00419de8(void*); bool fn_003df308(u32, u32); float fn_00bc39b0(float); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" void fn_00325d10(u32* p) { T* t = g_014a54b8->r->q; void* o = t->o; if (fn_00415e58(o)) { float f = fn_00419de8(o); *p = (int)fn_00bc39b0((float)(u32)*p * f + 0.99f); } if (fn_003df308(t->h, 0xD424CF88u)) *p = (u32)fn_00bc39b0((float)(u32)*p * 1.2f + 0.99f); }

