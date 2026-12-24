extern "C" void stub_any();
#include "wkc2.h"
extern "C" { int fn_01059308(u32); int fn_01059408(u32); int fn_010591e8(u32); void fn_00b2e380(void*, u32); }
static inline void CK(bool b) { if (!b) __asm__ volatile ("tw 31,1,1"); }
struct T { int x; u32 a, b; char y[744]; void* p; u32 n; };
void f(T* t) { if (t->p) { int r = fn_01059308(t->a); CK(r == 0); r = fn_01059408(t->a); CK(r == 0); fn_010591e8(t->b); CK(r == 0); fn_00b2e380(t->p, t->n); t->p = 0; t->n = 0; } }
// as ._Z1fP1T 00b2a538
