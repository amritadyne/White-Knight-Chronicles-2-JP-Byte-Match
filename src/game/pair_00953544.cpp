#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
struct v3 { float x, y, z; v3() {} v3(float a, float b, float c) : x(a), y(b), z(c) {} v3(const v3& o) : x(o.x), y(o.y), z(o.z) {} v3& operator=(const v3& o) { x = o.x; y = o.y; z = o.z; return *this; } void set(float a, float b, float c) { x = a; y = b; z = c; } };
struct v4 { float x, y, z, w; v4() {} v4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} v4(const v4& o) : x(o.x), y(o.y), z(o.z), w(o.w) {} v4& operator=(const v4& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };
struct R { char p[504]; u32 z : 17, f : 1, y : 14; int get() { return f; } }; struct B { char p[260]; void* c; }; struct A { char p[8]; B* b; }; struct G { char p[108]; A* a; }; extern G* g_00953544_0; extern "C" R* fn_00bc94c0(void*);
extern "C" float fn_00953544() { R* r = fn_00bc94c0(g_00953544_0->a->b->c); if (r && !r->get()) return 50.0f; return 120.0f; }
