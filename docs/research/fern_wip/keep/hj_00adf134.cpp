#include "wkc2.h"
struct Lc { u32 a, b; }; struct Mx { char z[16]; char m_16[24]; }; struct Cn { int m_0; u32 m_4; const char* m_8; const char* m_12; Lc m_16; }; extern "C" { extern const Lc g_011be250_; int fn_0105b1e8(Lc*, void*, char*); void fn_00adea8c(const char*, ...); const char* fn_00bcdd90(int); }
extern "C" { void fn_00ab6c68(Cn*); void fn_00ac7a50(char*, const char*, int); }
extern "C" void fn_00c5f384(Cn*);
void f(Cn* p, const char* n, const char* f, Mx* l) { fn_00ab6c68(p); p->m_8 = n; p->m_12 = f; fn_00c5f384(p); p->m_4 = 0x636f6e64; char b[8]; b[0] = 0; fn_00ac7a50(b, n, 8); p->m_16 = g_011be250_; int r = fn_0105b1e8(&p->m_16, l->m_16, b); if (__builtin_expect(r != 0, 0)) { fn_00adea8c("sys_lwcond_create failed for cond '%s': %d (%s)\n", p->m_8, r, fn_00bcdd90(r)); p->m_16 = g_011be250_; } }
// as ._Z1fP2CnPKcS2_P2Mx 00adf134
