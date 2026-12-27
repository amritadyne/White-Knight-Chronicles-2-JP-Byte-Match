#include "wkc2.h"
struct S { int z[4]; float v[5]; };
extern "C" float fn_005a8d74(void* z, const S* a, const S* b, int k) { if (k < 0) { int r = -1; float m = 0.0f; for (int i = 0; i < 5; i++) if (a->v[i] > m) { m = a->v[i]; r = i; } if (r < 0) return 0.0f; return b->v[r]; } return b->v[k]; }
