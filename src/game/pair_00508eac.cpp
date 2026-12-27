#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
struct v3 { float x, y, z; v3() {} v3(float a, float b, float c) : x(a), y(b), z(c) {} v3(const v3& o) : x(o.x), y(o.y), z(o.z) {} v3& operator=(const v3& o) { x = o.x; y = o.y; z = o.z; return *this; } void set(float a, float b, float c) { x = a; y = b; z = c; } };
struct v4 { float x, y, z, w; v4() {} v4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} v4(const v4& o) : x(o.x), y(o.y), z(o.z), w(o.w) {} v4& operator=(const v4& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };
extern "C" { static u8 __attribute__((noinline)) stub_005088c8(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } struct S { char p[288]; int t; char q[1188]; u64 a : 33, f : 1, b : 30; }; extern "C" void fn_0050b87c(void*);
extern "C" void fn_00508eac(S* s) { if ((int)s->f) if (stub_005088c8(s)) fn_0050b87c(&s->t); }
