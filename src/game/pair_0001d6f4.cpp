#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" void fn_00bc3190(int);
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
static inline float cl(float v, float lo, float hi) { if (v < lo) v = lo; else if (v > hi) v = hi; return v; } struct A { char p[20088]; float a, b; };
static inline int vol(float v) { int r = 0; if (!(v < 0.0f)) { r = 128; if (!(v > 1.0f)) r = (int)(v * 128.0f); } return r; }
extern "C" void fn_0001d6f4(A* a, float v) { v = cl(v, 0.0f, 1.0f); a->b = v; v *= a->a; int r = 0; if (!(v < 0.0f)) { if (v > 1.0f) r = 128; else r = (int)(v * 128.0f); } fn_00bc3190(r); }
