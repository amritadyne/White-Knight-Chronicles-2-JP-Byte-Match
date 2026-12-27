#include "wkc2.h"
struct Rc { float a, b, c, d; }; extern Rc g_008160ac_0;
#define R g_008160ac_0
static inline void cl(float* a, float* c, float l, float h) { float t = *a; if (t < l) { *c = t - l; *a = l; } else if (t > h) { *c = t - h; *a = h; } }
extern "C" void fn_008160ac(void* z, float* a, float* b, float* c, float* d) { float t = *a; float l = R.a; if (t < l || t > (l = R.b)) { *c = t - l; *a = l; } t = *b; l = R.c; if (t < l || t > (l = R.d)) { *d = t - l; *b = l; } }
