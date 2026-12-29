#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct VC { vector float v; float& operator[](int i) { return ((float*)this)[i]; } void set(float a, float b, float c) { float* f = (float*)this; f[0] = a; f[1] = b; f[2] = c; } };
struct Sv { u32 t, v; }; extern "C" { float fn_0003fa18(Sv*); int fn_0003f9e4(Sv*); }
struct G { char p[112]; void* k112; }; extern "C" { extern G* g_014fae3c; void fn_00214794(void*, vector float, float, float, float); void fn_00216dd8(void*, float, float, float); }
extern "C" int fn_0034012c(Sv* a, int n) { if (n <= 3) return 0; Sv* p = a; int m = fn_0003f9e4(p++); float x = 0, y = 0, z = 0; if (m == 0) { if (n <= 6) return 0; x = fn_0003fa18(p++); y = fn_0003fa18(p++); z = fn_0003fa18(p++); } float t = fn_0003fa18(p++); float u = fn_0003fa18(p++); float w = fn_0003fa18(p); void* o = g_014fae3c->k112; if (!o) return 0; if (m == 0) { VC v; v.set(x, y, z); fn_00214794(o, v.v, t, u, w); } else fn_00216dd8(o, t, u, w); return 1; }