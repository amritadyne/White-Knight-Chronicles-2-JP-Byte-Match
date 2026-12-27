from alt import *
for a in ('00ab8cd4','00abb03c'):
 s=src(a); run(a,[s.replace('if (!g_0141c61c_)',x) for x in ('if (__builtin_expect(!g_0141c61c_, 0))','if (__builtin_expect(g_0141c61c_ == 0, 0))')],300)
s=src('00ab8848'); V=[]
for r in ('bool','u8'):
 t='''#include "wkc2.h"
struct Fc; struct Pr { s64 a, b; };
extern "C" { static void __attribute__((noinline)) stub_00ac7a50(char* a, const char* b, int c) { __asm__ volatile ("" : : : "memory"); } static %s __attribute__((noinline)) stub_00ab8688(Fc* p, const char* s, Pr q) { %s r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
%s f(Fc* p, const char* s, Pr q) { char b[256]; stub_00ac7a50(b, s, 256); return stub_00ab8688(p, b, q); }
// as ._Z1fP2FcPKc2Pr 00ab8848
'''%(r,r,r); V.append(t)
run('00ab8848',V,400)
s=src('00ab8b9c'); V=[]
A='Sb a(gl(&p->m_248)); Sb b(gl(&p->m_264));'
for sg in ('static inline int ga(volatile int* p)',):
 t=s.replace('ga(&p->m_240)','p->m_240.g()').replace('ga(&p->m_256)','p->m_256.g()').replace('ga(&p->m_260)','p->m_260.g()').replace('gl(&p->m_248)','p->m_248.g()').replace('gl(&p->m_264)','p->m_264.g()')
 t=t.replace('struct Fc { char z[240]; int m_240; int y; s64 m_248; int m_256, m_260; s64 m_264; };','struct Ai { volatile int v; int g() { int r = v; __asm__ volatile ("isync" : : : "memory"); return r; } }; struct Al { volatile s64 v; s64 g() { s64 r = v; __asm__ volatile ("isync" : : : "memory"); return r; } }; struct Fc { char z[240]; Ai m_240; int y; Al m_248; Ai m_256, m_260; Al m_264; };')
 V.append(t); V.append(t.replace('volatile int v','int v').replace('volatile s64 v','s64 v')); V.append(s.replace('volatile int* p','int* p').replace('volatile s64* p','s64* p'))
 V.append(t.replace(A,'s64 x = p->m_248.g(); Sb a(x); s64 y = p->m_264.g(); Sb b(y);'))
run('00ab8b9c',V,900)
