#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
struct v3 { float x, y, z; v3() {} v3(float a, float b, float c) : x(a), y(b), z(c) {} v3(const v3& o) : x(o.x), y(o.y), z(o.z) {} v3& operator=(const v3& o) { x = o.x; y = o.y; z = o.z; return *this; } void set(float a, float b, float c) { x = a; y = b; z = c; } };
struct v4 { float x, y, z, w; v4() {} v4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} v4(const v4& o) : x(o.x), y(o.y), z(o.z), w(o.w) {} v4& operator=(const v4& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };
struct E { char p[404]; u32 r; }; struct P { u16 a; s16 h; }; struct S { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual P* cur(); }; extern "C" void fn_0004dfc8(E*, u32, u32, int, int); 
extern "C" void fn_007988b0(S* s, E* e) { u32 r = e->r; P* p = s->cur(); int a[4] = { 2312, 2295, 2284, 2301 }; for (int i = 0; i < 4; i++) fn_0004dfc8(e, r, a[i], 1, 0); fn_0004dfc8(e, r, a[p->h], 1, 1); }
