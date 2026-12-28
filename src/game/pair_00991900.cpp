#include "wkc2.h"
struct PI { void* p; operator u32() const { return (u32)p; } void operator=(u32 x) { p = (void*)x; } };
struct E { u32 z[2]; u32 k; PI u; u32 y[5]; }; struct S { u32 n; u32 z; E* e; };
extern "C" {
extern "C" E* fn_00991900(S* s, u32 k) { E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == k && e->u == 0) return e; return 0; }
}
