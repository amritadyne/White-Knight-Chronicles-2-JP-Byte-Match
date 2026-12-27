#include "wkc2.h"
extern "C" void fn_00bc8580(void*, const void*, u32); struct S { char p[96]; int n; void* d; void* q; }; static inline void cp(void* d, void* q, int n) { if (d && q && n > 0) fn_00bc8580(d, q, n * 64); }
extern "C" void fn_00968f4c(S* s) { int n = s->n; void* d = s->d; void* q = s->q; if (d && q && n > 0) fn_00bc8580(d, q, n * 64); }
