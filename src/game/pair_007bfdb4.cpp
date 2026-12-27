#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
struct v3 { float x, y, z; v3() {} v3(float a, float b, float c) : x(a), y(b), z(c) {} v3(const v3& o) : x(o.x), y(o.y), z(o.z) {} v3& operator=(const v3& o) { x = o.x; y = o.y; z = o.z; return *this; } void set(float a, float b, float c) { x = a; y = b; z = c; } };
struct v4 { float x, y, z, w; v4() {} v4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} v4(const v4& o) : x(o.x), y(o.y), z(o.z), w(o.w) {} v4& operator=(const v4& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };
struct E { char p[404]; void* r; }; struct P { u16 a; s16 h; }; struct S { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual P* cur(); char z0[120]; int st; }; extern "C" void fn_0004dfc8(E*, void*, u32, int, bool); extern "C" int fn_00048e64(E*, int, int); 
extern "C" void fn_007bfdb4(S* s, E* e) { void* r = e->r; P* p = s->cur(); if (s->st) return; for (u32 i = 0; i < 5; i++) { bool b = i == p->h; fn_0004dfc8(e, r, fn_00048e64(e, 297, 150) + i, 1, b); } }
