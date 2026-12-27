#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Fo { int z[2]; u32 m_8; }; struct Nt { int z[3]; int m_12; s16 z1; s16 m_18; int m_20; char z2[280]; int m_304, m_308, m_312; }; extern "C" { int fn_00a81250(int); void* fn_00a95398(int, int, Fo**); void fn_00a92520(); void fn_00a91634(); }
static void __attribute__((noinline)) stub_00aa39cc(Nt*) { __asm__ volatile ("" : : : "memory"); }
void f(Nt* n) { if (n->m_304 < 0) return; if (n->m_308 < 0) return; if (n->m_312 < 0) return; if (!fn_00a81250(n->m_308)) return; Fo* o; if ((int)fn_00a95398(n->m_18, n->m_20, &o) == 0) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsndnote.c", 669, "failed to file stream file (%d,%d)\n", n->m_18, n->m_20); } else { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsndnote.c", 665, "failed to file stream file (%s,%d)\n", o->m_8, n->m_20); } stub_00aa39cc(n); fn_00a92520(); n->m_12 = (n->m_12 | 128) & ~98; fn_00a91634(); }
// as ._Z1fP2Nt 00aa41f8
