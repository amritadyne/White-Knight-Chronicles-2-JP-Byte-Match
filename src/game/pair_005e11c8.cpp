#include "wkc2.h"
struct S { char p[36]; int* e; u32 n; };
extern "C" u32 fn_005e11c8(S* s) { int* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (!*e) return i; return -1; }
