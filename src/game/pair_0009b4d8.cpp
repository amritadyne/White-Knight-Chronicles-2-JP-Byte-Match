#include "wkc2.h"

#include "wkc2_vmath.h"
extern "C" struct V { vec v; }; struct F { float x, y, z; u32 w; }; extern "C" { void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3a40(void*); void fn_00bc3e30(void*, vec*); } struct S { char p[160]; void* h; }; extern "C" { static inline vec mk(float x, float y, float z) { union { F f; vec v; } u; u.f.x = x; u.f.y = y; u.f.z = z; u.f.w = 0; return u.v; } void fn_0009b4d8(S* s, float x, float y, float z) { fn_00bc3a20(fn_00096b70()); void* h = s->h; vec v = mk(x, y, z); fn_00bc3e30(h, &v); fn_00bc3a40(fn_00096b70()); } }
