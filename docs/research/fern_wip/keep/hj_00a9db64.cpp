#include "wkc2.h"
struct F3 { u16 a, b, c; };
static inline void sb(F3* t, int n) { u16* p = (u16*)t; u16* q = p + 1; u16* r = p + 2; s64 v = ((u64)*r << 32 | *p) | (*q << 16 | (u64)1 << n); p[0] = v; p[1] = v >> 16; p[2] = v >> 32; }
static inline u32 tb(F3* t, int n) { return (t->a >> n) & 1; }
struct Pt { int a, b; }; struct Gg { int z[11]; int m_44; Pt m_48[81]; int m_696; }; extern Gg g_01538b14_; struct Vo { char z[17]; s8 m_17; char y[14]; s16 m_32, y2, m_36, y3, m_40, m_42; char x[16]; F3 m_60, m_66; int m_72; s16 m_76; };
extern "C" void fn_00aa6e64(F3*, int, int);
void f(Vo* v, int k) { int x = (((v->m_36 * g_01538b14_.m_44 >> 12) * g_01538b14_.m_48[v->m_32].b >> 12) * (v->m_42 * v->m_40 >> 7)) >> 12; if (g_01538b14_.m_696) x = v->m_17 >= 0 ? x : 0; if (k) { fn_00aa6e64(&v->m_60, 8, x); } else { if (tb(&v->m_66, 8) && v->m_76 == x) return; v->m_76 = x; sb(&v->m_60, 8); sb(&v->m_66, 8); } }
// as ._Z1fP2Voi 00a9db64
