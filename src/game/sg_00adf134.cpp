#include "wkc2.h"
struct Lc_00adf134 { u32 a, b; }; struct Mx_00adf134 { char z[16]; char m_16[24]; }; struct Cn_00adf134 { int m_0; u32 m_4; const char* m_8; const char* m_12; Lc_00adf134 m_16; }; extern "C" { extern const Lc_00adf134 g_011be250_; int fn_0105b1e8(Lc_00adf134*, void*, char*); static void __attribute__((noinline)) stub_00adea8c(const char*, ...) { __asm__ volatile ("" : : : "memory"); } const char* fn_00bcdd90(int); }
extern "C" { void fn_00ab6c68(Cn_00adf134*); int fn_00ac7a50(char*, const char*, int); }
extern "C" void fn_00c5f384(Cn_00adf134*);
void f_00adf134(Cn_00adf134* p, const char* n, const char* f, Mx_00adf134* l) { fn_00ab6c68(p); p->m_8 = n; p->m_12 = f; fn_00c5f384(p); p->m_4 = 0x636f6e64; char b[8]; b[0] = 0; fn_00ac7a50(b, n, 8); p->m_16 = g_011be250_; int r = fn_0105b1e8(&p->m_16, l->m_16, b); if (__builtin_expect(r != 0, 0)) { stub_00adea8c("sys_lwcond_create failed for cond '%s': %d (%s)\n", p->m_8, r, fn_00bcdd90(r)); p->m_16 = g_011be250_; } }
// as ._Z10f_00adf134P11Cn_00adf134PKcS2_P11Mx_00adf134 00adf134
