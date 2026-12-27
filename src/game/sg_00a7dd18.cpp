#include "wkc2.h"
struct Nd_00a7dd18 { Nd_00a7dd18* m_0; Nd_00a7dd18* m_4; int m_8; };
template<class T_00a7dd18> static inline T_00a7dd18* nxt(Nd_00a7dd18* s) { Nd_00a7dd18* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a7dd18*)n; }
struct Ns_00a7dd18 : Nd_00a7dd18 { int z[3]; int m_24; }; struct Gn_00a7dd18 { int a; Nd_00a7dd18 m_4; int z16[12]; struct E48_00a7dd18 { char z[148]; }* m_64; int m_68; }; extern Gn_00a7dd18 g_01534ab0_; typedef __builtin_va_list va_list; extern "C" int fn_01056944(char*, const char*, va_list);
extern "C" { static int __attribute__((noinline)) stub_00a7dc24(int, const char*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
int f_00a7dd18(int a, const char* s, int k, ...) { char b[256]; va_list v; __builtin_va_start(v, k); fn_01056944(b, s, v); void* p = 0; if (k >= 0 && k < g_01534ab0_.m_68) p = &g_01534ab0_.m_64[k]; return stub_00a7dc24(a, b, p); }
// as ._Z10f_00a7dd18iPKciz 00a7dd18
