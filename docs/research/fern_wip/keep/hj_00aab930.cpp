#include "wkc2.h"
struct Sl { int m_0; char m_4[8]; char m_12[16]; char m_28[572]; }; struct Gs { u32 a[2]; Sl m_8[16]; }; extern Gs g_0153abe0_; extern "C" int fn_00bc97a0(const char*, const char*);
static int __attribute__((noinline)) stub_00ab51a4(const char*, const char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(const char* n) { for (int i = 0; i < 16; i++) { if (g_0153abe0_.m_8[i].m_0 < 0) continue; if (g_0153abe0_.m_8[i].m_12[0] == 0) continue; if (fn_00bc97a0(g_0153abe0_.m_8[i].m_12, n) == 0) return i; } return -1; }
// as ._Z1fPKc 00aab930
