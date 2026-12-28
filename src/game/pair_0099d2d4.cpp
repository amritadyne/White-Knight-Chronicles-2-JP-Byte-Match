#include "wkc2.h"
struct V4 { float x, y, z, w; }; inline float dt(const V4& a, const V4& b) { return a.x * b.x + a.y * b.y + a.z * b.z + a.w * b.w; } 
extern "C" {
extern "C" void fn_0099d2d4(void*, V4* o, const V4* m, const V4* v) { float a = dt(*v, m[0]); float b = dt(*v, m[1]); float c = dt(*v, m[2]); float d = dt(*v, m[3]); o->x = a; o->y = b; o->z = c; o->w = d; }
}
