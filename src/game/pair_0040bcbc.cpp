#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
struct v3 { float x, y, z; v3() {} v3(float a, float b, float c) : x(a), y(b), z(c) {} v3(const v3& o) : x(o.x), y(o.y), z(o.z) {} v3& operator=(const v3& o) { x = o.x; y = o.y; z = o.z; return *this; } void set(float a, float b, float c) { x = a; y = b; z = c; } };
struct v4 { float x, y, z, w; v4() {} v4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} v4(const v4& o) : x(o.x), y(o.y), z(o.z), w(o.w) {} v4& operator=(const v4& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };
#include "wkc2_vmath.h"
extern "C" struct Q { char p[2892]; v3 v; float w; }; struct S { int z; Q* q; }; extern "C" void fn_0040bcbc(S* s, vf4 v, float w) { Q* q = s->q; if (!q) return; const float* p = (float*)&v; q->v.x = p[0]; q->v.y = p[1]; q->v.z = p[2]; q->w = w; }
