#include "wkc2.h"
#include "wkc2.h"
struct SV { int t, v; }; extern "C" float fn_00041b94(SV*);
static inline SV* rd(SV* v, float& f) { f = fn_00041b94(v); return v + 1; } static inline float gt(SV*& v) { float f = fn_00041b94(v); ++v; return f; } struct I { SV* p; I(SV* v) : p(v) {} I operator++(int) { I t = *this; ++p; return t; } SV* operator*() { return p; } };
extern "C" int fn_0052415c(SV* v, int n, float** o) { float* p = *o; v = rd(v, p[0]); v = rd(v, p[1]); v = rd(v, p[2]); v = rd(v, p[3]); v = rd(v, p[4]); v = rd(v, p[5]); v = rd(v, p[6]); return 0; }
