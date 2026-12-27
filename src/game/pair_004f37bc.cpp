#include "wkc2.h"
extern "C" u32 g_any; struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; struct D { union { struct { float x, y, z, w; }; float v[4]; }; };
static inline D fd(const float* f, float k) { float x = f[0] / k, y = f[1] / k, z = f[2] / k, w = f[3] / k; D t; t.x = x; t.y = y; t.z = z; t.w = w; return t; } extern "C" char* __attribute__((noinline)) stub_004e11c4() { g_any++; return (char*)g_any; } 
extern "C" int fn_004f37bc(SV* v) { float a_[4]; D& a = *(D*)a_; a_[0] = fn_0003fa18(v++); a_[1] = fn_0003fa18(v++); a_[2] = fn_0003fa18(v++); a_[3] = fn_0003fa18(v); char* p = stub_004e11c4(); FIELD(D, p, 5172) = fd(&a.v[0], 255.0f); return 1; }
