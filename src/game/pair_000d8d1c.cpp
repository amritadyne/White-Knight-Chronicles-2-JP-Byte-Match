#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
struct v3 { float x, y, z; v3() {} v3(float a, float b, float c) : x(a), y(b), z(c) {} v3(const v3& o) : x(o.x), y(o.y), z(o.z) {} v3& operator=(const v3& o) { x = o.x; y = o.y; z = o.z; return *this; } void set(float a, float b, float c) { x = a; y = b; z = c; } };
struct v4 { float x, y, z, w; v4() {} v4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} v4(const v4& o) : x(o.x), y(o.y), z(o.z), w(o.w) {} v4& operator=(const v4& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };
static inline void st3(float* o, float x, float y, float z) { o[0] = x; o[1] = y; o[2] = z; } static inline void sz3(v3* o, float x, float y, float z) { o->z = z; o->x = x; o->y = y; } static inline void st4(float* o, float x, float y, float z, float w) { o[0] = x; o[1] = y; o[2] = z; o[3] = w; }
struct D_000d8d1c { int a, b; v4 v; bool k; D_000d8d1c(); virtual void f(); }; D_000d8d1c::D_000d8d1c() { a = 0; b = 0; v.set(0, 0, 0, 0); k = 1; }
