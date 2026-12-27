#include "wkc2.h"
static inline float cl(float v) { return v < 0.0f ? 0.0f : v > 1.0f ? 1.0f : v; } struct T { char p[8972]; float v; }; struct G { char p[60]; T* t; }; extern G* g_001e452c_0; extern "C" float fn_00041b94(void*);
extern "C" int fn_001e452c(void* s, int n) { if (n > 0) { T* t = g_001e452c_0->t; float v = fn_00041b94(s); if (v < 0.0f) v = 0.0f; else if (v > 1.0f) v = 1.0f; t->v = v; return 0; } return 1; }
