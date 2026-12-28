// flags: -O2
#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Ev { int a; u32 b; int c, d; }; struct Qu { Ev* p; void* n; int w; int z; }; struct Sy { int z0; int m_4; int m_8; int m_12; int m_16; int m_20; u32 m_24; int m_28; }; extern "C" {  void fn_00a92520(); void fn_00a91634(); }
extern "C" { extern Sy g_01538dd0_; }
#define g_sy g_01538dd0_

static void __attribute__((noinline)) stub_00aa524c(int, u32, int, int) { __asm__ volatile ("" : : : "memory"); }
static __attribute__((noinline)) void stub_00aa5d44(void*, const char*, int, const char*, ...) { __asm__ volatile ("" : : : "memory"); }
void f(int i, int a, u32 b, int c, int d) { if (g_sy.m_12) { Qu* q = (Qu*)(i + g_sy.m_24 * 16); if (g_sy.m_28 > q->n) { Ev* v = (Ev*)((u32)q->p + q->w * 16); v->a = a; v->b = b; v->c = c; v->d = d; fn_00a92520(); q->n++; q->w = (q->w + 1) % g_sy.m_28; fn_00a91634(); } else { if (g_0141b690_[0] & 1) stub_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsys.c", 1436, "overflow callback\n"); } } else stub_00aa524c(a, b, c, d); }
// as ._Z1fiijii 00aa5e18
