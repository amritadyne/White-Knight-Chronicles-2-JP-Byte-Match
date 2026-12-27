#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
struct v3 { float x, y, z; v3() {} v3(float a, float b, float c) : x(a), y(b), z(c) {} v3(const v3& o) : x(o.x), y(o.y), z(o.z) {} v3& operator=(const v3& o) { x = o.x; y = o.y; z = o.z; return *this; } void set(float a, float b, float c) { x = a; y = b; z = c; } };
struct v4 { float x, y, z, w; v4() {} v4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} v4(const v4& o) : x(o.x), y(o.y), z(o.z), w(o.w) {} v4& operator=(const v4& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };
static inline void st3(float* o, float x, float y, float z) { o[0] = x; o[1] = y; o[2] = z; } static inline void sz3(v3* o, float x, float y, float z) { o->z = z; o->x = x; o->y = y; } static inline void st4(float* o, float x, float y, float z, float w) { o[0] = x; o[1] = y; o[2] = z; o[3] = w; }
extern "C" struct F { u8 a : 3, b : 1, c : 1, d : 3; }; struct S { u8 z; union { volatile F f; volatile u8 k; }; char p[18]; u32 v; int c() { return (k >> 3) & 1; } int b() { return (k >> 4) & 1; } }; extern "C" u32 fn_0014fe34(S* s) { u32 r = 3; if (!s->c() && s->b()) r = s->v; return r; }
