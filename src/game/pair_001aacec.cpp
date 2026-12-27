#include "wkc2.h"
struct S { char p[704]; u64 a : 8, g : 3, b : 53; char q[20]; float v; char r[80]; u32 n; float t[5]; char u[96]; u64 c : 32, f : 1, d : 31; };
extern "C" u32 fn_001aacec(S* s) { if (!(int)s->f) return s->n; float k = s->g ? 3.0f : 1.0f; for (int i = 0; i < 5; i++) if (k * s->t[i] > s->v) return i; return 4; }
