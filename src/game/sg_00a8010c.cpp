#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct V9_00a8010c { void *m_0, *m_4, *m_8, *m_12, *m_16, *m_20, *m_24, *m_28, *m_32, *m_36; }; struct Ge_00a8010c { char z[100]; V9_00a8010c m_100; }; Ge_00a8010c g_01534b84_ = {1}; extern "C" void* memcpy(void*, const void*, unsigned long); extern "C" void* memset(void*, int, unsigned long);
void f_00a8010c(const V9_00a8010c* p) { if (p) { if (p->m_4 && p->m_20 && p->m_28 && p->m_32 && p->m_36) { __builtin_memcpy(&g_01534b84_.m_100, p, sizeof(V9_00a8010c)); } else { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 728, "invalid replace file stream functions\n"); } } else { __builtin_memset(&g_01534b84_.m_100, 0, sizeof(V9_00a8010c)); } }
// as ._Z10f_00a8010cPK11V9_00a8010c 00a8010c
