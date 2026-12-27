#include "wkc2.h"
static inline int ga(volatile int* p) { int r = *p; __asm__ volatile ("isync" : : : "memory"); return r; }
static inline s64 gl(volatile s64* p) { s64 r = *p; __asm__ volatile ("isync" : : : "memory"); return r; }
struct Fc { char z[240]; int m_240; int y; s64 m_248; int m_256, m_260; s64 m_264; }; extern "C" { void fn_00ac77d4(s64, float*, const char**); int fn_00bcdc20(char*, u32, const char*, ...); void fn_00adea8c(const char*, ...); }
struct Sb { float f; const char* u; char b[100]; Sb(s64 v) { fn_00ac77d4(v, &f, &u); fn_00bcdc20(b, 100, "%0.1f%s", f, u); b[99] = 0; } };
void f(Fc* p, const char* n) { Sb a(gl(&p->m_248)); Sb b(gl(&p->m_264)); fn_00adea8c("%s statistics:\n  Cache hits:   %-8lu (%s)\n  Cache misses: %-8lu (%s)\n", n, (u32)ga(&p->m_240), a.b, (u32)ga(&p->m_256), (u32)ga(&p->m_260), b.b); }
// as ._Z1fP2FcPKc 00ab8b9c
