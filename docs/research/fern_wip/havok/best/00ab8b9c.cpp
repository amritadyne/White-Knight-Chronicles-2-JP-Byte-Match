#include "wkc2.h"
static inline int ga(volatile int* p) { int r = *p; __asm__ volatile ("isync" : : : "memory"); return r; }
static inline s64 gl(volatile s64* p) { s64 r = *p; __asm__ volatile ("isync" : : : "memory"); return r; }
struct Ai { volatile int v; int g() { int r = v; __asm__ volatile ("isync" : : : "memory"); return r; } }; struct Al { volatile s64 v; s64 g() { s64 r = v; __asm__ volatile ("isync" : : : "memory"); return r; } }; struct Fc { char z[240]; Ai m_240; int y; Al m_248; Ai m_256, m_260; Al m_264; }; extern "C" { void fn_00ac77d4(s64, float*, const char**); int fn_00bcdc20(char*, u32, const char*, ...); void fn_00adea8c(const char*, ...); }
struct Sb { float f; const char* u; char b[100]; Sb(s64 v) { fn_00ac77d4(v, &f, &u); fn_00bcdc20(b, 100, "%0.1f%s", f, u); b[99] = 0; } };
void f(Fc* p, const char* n) { Sb a(p->m_248.g()); Sb b(p->m_264.g()); fn_00adea8c("%s statistics:\n  Cache hits:   %-8lu (%s)\n  Cache misses: %-8lu (%s)\n", n, (u32)p->m_240.g(), a.b, (u32)p->m_256.g(), (u32)p->m_260.g(), b.b); }
// as ._Z1fP2FcPKc 00ab8b9c
