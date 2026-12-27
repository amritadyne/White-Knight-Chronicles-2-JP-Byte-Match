#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
struct v3 { float x, y, z; v3() {} v3(float a, float b, float c) : x(a), y(b), z(c) {} v3(const v3& o) : x(o.x), y(o.y), z(o.z) {} v3& operator=(const v3& o) { x = o.x; y = o.y; z = o.z; return *this; } void set(float a, float b, float c) { x = a; y = b; z = c; } };
struct v4 { float x, y, z, w; v4() {} v4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} v4(const v4& o) : x(o.x), y(o.y), z(o.z), w(o.w) {} v4& operator=(const v4& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };
struct Q { char p[4396]; int f; }; struct S { char p[36]; Q* q; char r[232]; u32 a : 5, f : 1, b : 26; u8 get() { return f; } };extern "C" { static void __attribute__((noinline)) stub_008899c8(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } 
extern "C" { static void __attribute__((noinline)) stub_00889c00(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } 
extern "C" int fn_00889ca0(S* s, void* a, void* b) { if (s->get()) { s->f = 0; s->q->f |= 8; } stub_008899c8(s, b); stub_00889c00(s); return 1; }
