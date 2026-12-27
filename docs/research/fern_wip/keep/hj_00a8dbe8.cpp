#include "wkc2.h"
struct Th { void* m_0; int y; void* m_8; signed char m_12, m_13; char x[2]; int m_16; void *m_20, *m_24; }; struct Gd { char z[268]; void* m_268; }; extern Gd g_01534ce0_; extern int g_0141b690_[]; extern "C" { int fn_00aa5b28(const char*, ...); void fn_00a93008(void*, int); void fn_00a891c0(); void fn_00a90464(void*); }
static void __attribute__((noinline)) stub_00a8cf7c(void*, void*, void*) { __asm__ volatile ("" : : : "memory"); }
void* f(void* p) { Th* t = (Th*)p; if (g_0141b690_[0] & 4) fn_00aa5b28(" started sound task thread\n"); s8 e; while (fn_00a93008(t->m_0, 1), (e = t->m_12) == 0) { switch (t->m_16) { case 0: stub_00a8cf7c(t->m_8, t->m_20, t->m_24); } fn_00a93008(g_01534ce0_.m_268, 1); t->m_13 = e; fn_00a891c0(); fn_00a90464(g_01534ce0_.m_268); } if (g_0141b690_[0] & 4) fn_00aa5b28(" finished sound task thread\n"); return 0; }
// as ._Z1fPv 00a8dbe8
