#include "wkc2.h"
struct T_00a526ac; struct Sy_00a526ac { char z[120]; T_00a526ac* m_120; };
extern "C" { static int __attribute__((noinline)) stub_00a5265c(void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
T_00a526ac* f_00a526ac(Sy_00a526ac* s) { T_00a526ac* t = s->m_120; if (!t) return 0; return stub_00a5265c(t) == 1 ? t : 0; }
// as ._Z10f_00a526acP11Sy_00a526ac 00a526ac
