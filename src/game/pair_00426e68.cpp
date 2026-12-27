#include "wkc2.h"
struct S { char p[1816]; float r[3]; float b[3]; u32 find(float d) const { for (int i = 0; i < 3; i++) if (r[i] * r[i] >= d) return i; return 2; } };
extern "C" float fn_00426e68(S* s, float d) { for (int i = 0; i < 3; i++) if (s->r[i] * s->r[i] >= d) return s->b[i]; return s->b[2]; }
