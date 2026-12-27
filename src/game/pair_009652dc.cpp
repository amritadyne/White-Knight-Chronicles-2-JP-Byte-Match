#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
struct v3 { float x, y, z; v3() {} v3(float a, float b, float c) : x(a), y(b), z(c) {} v3(const v3& o) : x(o.x), y(o.y), z(o.z) {} v3& operator=(const v3& o) { x = o.x; y = o.y; z = o.z; return *this; } void set(float a, float b, float c) { x = a; y = b; z = c; } };
struct v4 { float x, y, z, w; v4() {} v4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} v4(const v4& o) : x(o.x), y(o.y), z(o.z), w(o.w) {} v4& operator=(const v4& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };
struct E { char p[264]; }; struct G { int z; E* e; int y; int n; }; struct S { char p[32]; G* g; char q[12]; int k; }; struct H { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void vf(E*, int); }; extern "C" void fn_0097e214(E*, int); 
extern "C" int fn_009652dc(S* s, H* h) { G* g = s->g; if (!h) return 0; if (!g) return 0; s->k = 2; int i = g->n; g->n = i + 1; E* e = &g->e[i]; if (!e) return 0; h->vf(e, 64); fn_0097e214(e, 17); return 1; }
