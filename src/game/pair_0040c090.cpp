#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
struct v3 { float x, y, z; v3() {} v3(float a, float b, float c) : x(a), y(b), z(c) {} v3(const v3& o) : x(o.x), y(o.y), z(o.z) {} v3& operator=(const v3& o) { x = o.x; y = o.y; z = o.z; return *this; } void set(float a, float b, float c) { x = a; y = b; z = c; } };
struct v4 { float x, y, z, w; v4() {} v4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} v4(const v4& o) : x(o.x), y(o.y), z(o.z), w(o.w) {} v4& operator=(const v4& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };
#include "wkc2_vmath.h"
struct P3 { float x, y, z; void set(const vf4& v) { const v4* p = (const v4*)(u32)&v; x = p->x; y = p->y; z = p->z; } P3& operator=(const P3& o) { x = o.x; y = o.y; z = o.z; return *this; } }; struct Q { char p[3132]; P3 a, b; }; struct S { int z; Q* q; };
extern "C" void fn_0040c090(S* s, vf4 a, vf4 b) { const v4* x = (const v4*)(u32)&a; const v4* y = (const v4*)(u32)&b; Q* q = s->q; if (!q) return; q->a.x = x->x; q->a.y = x->y; q->a.z = x->z; q->b.x = y->x; q->b.y = y->y; q->b.z = y->z; }
