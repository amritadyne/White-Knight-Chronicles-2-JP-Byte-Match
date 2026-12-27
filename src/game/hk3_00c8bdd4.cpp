// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
static inline int bi(float f) { union { float f; int i; } u; u.f = f; return u.i; }
float f_00c8bdd4(float r) { int i = bi(r); int e = i & 0x7f800000; int n = (int)r; float f = (float)n; if (bi(f - r) == 0) return r; if (e > 0x4b7fffff) return r; if (i >= 0) return f; return (float)(n - 1); }
// as ._Z10f_00c8bdd4f 00c8bdd4
