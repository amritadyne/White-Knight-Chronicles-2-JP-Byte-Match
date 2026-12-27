#include "wkc2.h"
extern "C" { extern const char g_01205de8_[]; extern const char g_01205f58_[]; int fn_00ab51a4(const char*, const char*); u32 fn_00bc8710(const char*); }
extern "C" { void fn_00ab515c(char*, const char*, int); void fn_00ab53a8(char*, const char*, int); }
struct Pa_00aad5d4 { char z[28]; char m_28[256]; char m_284[256]; };
void f_00aad5d4(Pa_00aad5d4* p, const char* s, char* d, int n) { fn_00ab515c(d, g_01205de8_, n); if (fn_00ab51a4(s, p->m_28)) s += fn_00bc8710(p->m_28); fn_00ab53a8(d, p->m_28, n); if (p->m_284[0]) { if (fn_00ab51a4(s, p->m_284)) s += fn_00bc8710(p->m_284); fn_00ab53a8(d, p->m_284, n); } if (*s != 47) fn_00ab53a8(d, g_01205f58_, n); fn_00ab53a8(d, s, n); }
// as ._Z10f_00aad5d4P11Pa_00aad5d4PKcPci 00aad5d4
