#include "wkc2.h"
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<8>;
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
struct v3 { float x, y, z; v3() {} v3(float a, float b, float c) : x(a), y(b), z(c) {} v3(const v3& o) : x(o.x), y(o.y), z(o.z) {} v3& operator=(const v3& o) { x = o.x; y = o.y; z = o.z; return *this; } void set(float a, float b, float c) { x = a; y = b; z = c; } };
struct v4 { float x, y, z, w; v4() {} v4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} v4(const v4& o) : x(o.x), y(o.y), z(o.z), w(o.w) {} v4& operator=(const v4& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };
struct Q { int a; int* b; int g() { return *b + a; } }; struct R { int z; Q q; }; struct H { R* r; u32 id() { return r ? r->q.g() : 0; } }; struct E { H h; int y[3]; }; struct S { char p[944]; int n; E e[1]; };
extern "C" int fn_001aade4(S* s, H* h) { u32 id = h->id(); for (u32 i = 0; i < s->n; i++) if (s->e[i].h.id() == id) return 1; return 0; }
