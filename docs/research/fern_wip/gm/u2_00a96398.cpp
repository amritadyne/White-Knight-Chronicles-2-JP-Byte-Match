#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; }; struct Sn : Nd { char z[100]; void* m_112; }; struct Gc { u32 z[2]; int m_8; u32 z2[8]; char m_44[20]; int m_64, m_68; }; struct Q { char z[24]; const char* m_24; char z1[92]; char m_120[16]; };
extern "C" { extern Gc g_01538a80_; int fn_00a93740(Sn**); void fn_00a96130(void*); int fn_00a9614c(void*, Sn*, const char*); }
void f(Q* p) { 
char* q = p->m_120; fn_00a96130(q); if (p->m_24 && p->m_24[0]) { Sn** b = (Sn**)__builtin_alloca(g_01538a80_.m_8 * 4); int n = fn_00a93740(b); for (int i = 0; i < n; i++) { Sn* s = b[i]; if (s->m_112) { int w = g_01538a80_.m_64; w += fn_00a9614c(q, s, p->m_24); g_01538a80_.m_64 = w; } } } }
// as ._Z1fP1Q 00a96398
