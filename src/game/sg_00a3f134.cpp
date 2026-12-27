#include "wkc2.h"
struct Kg_00a3f134 { int z[2]; char m_8[128]; char m_136[128]; char m_264[128]; char m_392[128]; }; extern "C" { extern Kg_00a3f134* g_014313c4_[]; }
extern "C" { void* fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); }
void f_00a3f134(u32 k, const void* s) { char* p; switch (k & 0xc0000000) { case 0: p = g_014313c4_[0]->m_136; break; case 1073741824: p = g_014313c4_[0]->m_392; break; case 2147483648u: p = g_014313c4_[0]->m_8; break; case 3221225472u: p = g_014313c4_[0]->m_264; break; default: return; } if (!p) return; if (s) fn_00bc8580(p, s, 128); else fn_00bc80a0(p, 0, 128); }
// as ._Z10f_00a3f134jPKv 00a3f134
