#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct V9 { void *m_0, *m_4, *m_8, *m_12, *m_16, *m_20, *m_24, *m_28, *m_32, *m_36; }; struct Ge { char z[100]; V9 m_100; }; extern "C" { extern Ge g_01534b84_; } extern "C" void* memcpy(void*, const void*, unsigned long); extern "C" void* memset(void*, int, unsigned long);
void f(const V9* p) { if (p) { if (p->m_4 && p->m_20 && p->m_28 && p->m_32 && p->m_36) { __builtin_memcpy(&g_01534b84_.m_100, p, sizeof(V9)); } else { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 728, "invalid replace file stream functions\n"); } } else { __builtin_memset(&g_01534b84_.m_100, 0, sizeof(V9)); } }
// as ._Z1fPK2V9 00a8010c
