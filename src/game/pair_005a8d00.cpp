#include "wkc2.h"
struct S { char p[16]; float f[5]; };
extern "C" float fn_005a8d00(void* z, const S* a, int c, const S* b, int i) { if (i < 0) { float m = 0.0f; for (int j = 0; j < 5; j++) if (a->f[j] >= m) m = a->f[j]; return m; } return b->f[i] + a->f[i]; }
