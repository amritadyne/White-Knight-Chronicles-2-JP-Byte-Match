#include "wkc2.h"
struct Qq_00a3c544 { int z[5]; void* m_20; int m_24; };
extern "C" { static int __attribute__((noinline)) stub_00a3c3fc(Qq_00a3c544*, void*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a3c544(Qq_00a3c544* q, u32 p) { if (!q) return 2; if (!p && q->m_24) return 2; if (p && !q->m_20) return 201; return stub_00a3c3fc(q, (void*)p, q->m_20); }
// as ._Z10f_00a3c544P11Qq_00a3c544j 00a3c544
