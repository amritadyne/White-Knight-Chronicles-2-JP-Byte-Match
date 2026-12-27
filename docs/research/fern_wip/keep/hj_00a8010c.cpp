#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct V9 { void *m_0, *m_4, *m_8, *m_12, *m_16, *m_20, *m_24, *m_28, *m_32, *m_36; }; struct Ge { char z[100]; char m_100[40]; }; extern Ge g_01534b84_; extern "C" void* memcpy(void*, const void*, unsigned long); extern "C" void* memset(void*, int, unsigned long);
void f(V9* p) { if (p) { if (p->m_4 && p->m_20 && p->m_28 && p->m_32 && p->m_36) { *(V9*)g_01534b84_.m_100 = *p; } else { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 728, "invalid replace file stream functions\n"); } } else { memset(g_01534b84_.m_100, 0, 40); } }
// as ._Z1fP2V9 00a8010c
