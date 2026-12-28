// flags: -O2
#include "wkc2.h"
struct Pl { char z[28]; char** m_28; u32 m_32, m_36; char* at(u32 i) { return m_28[i < m_36 ? i : 0]; } }; struct Da { char z[492]; Pl m_492; }; extern "C" { u32 fn_00bc8710(const char*); int fn_00bcdd80(const char*, const char*, u32); char* fn_00bcdd30(const char*, int); }
static void __attribute__((noinline)) stub_00ac7a50(char*, const char*, int) { __asm__ volatile ("" : : : "memory"); }
int f(Da* p, u32 i, const char* s, char* o) { unsigned long long h__ = (u32)s; int n = fn_00bc8710(s); if (n == 1) n = 0;u32 k = i < p->m_492.m_36 ? i : 0; const char* q = p->m_492.m_28[k]; int c = fn_00bcdd80(q, ((const char*)(u32)h__), n); if (c || q[n] != 47) return 0; if (o) { stub_00ac7a50(o, ((const char*)(u32)h__), 256); o[n] = 47; stub_00ac7a50(o + n + 1, q + n + 1, 256 - (n + 1)); char* z = fn_00bcdd30(o + n + 1, 47); if (z) *z = 0; } return 1; }
// as ._Z1fP2DajPKcPc 00abefd0
