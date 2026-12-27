#include "wkc2.h"
struct Fd_00a43094 { char z[48]; void* m_48; }; void fn_x();struct Bk_00a43094 { void* m_0; int m_4; u8 m_8; int* m_12; int* m_16; u32 m_20, m_24; int* m_28; Fd_00a43094* m_32; int m_36; int* m_40; u32 m_44; u8 m_48; int y[5]; void* m_72; };extern "C" Bk_00a43094 g_015346b8_ = {0};
extern "C" u32 fn_00a40024(void**, u32);
extern "C" void fn_00a4322c();
extern "C" { static u32 __attribute__((noinline)) stub_00a41c5c(int, int, void (*)()) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a43094(u32 a, u32 n, u32 k, void* b) { if (n > 256 || k > 256) return 2; if (g_015346b8_.m_8 == 1) { g_015346b8_.m_36++; return 0; } g_015346b8_.m_24 = n; g_015346b8_.m_20 = k; g_015346b8_.m_44 = a; g_015346b8_.m_72 = b; u32 r = fn_00a40024((void**)&g_015346b8_.m_16, k * 4); if (r) return r; u32 m = n * k; u32 e = fn_00a40024((void**)&g_015346b8_.m_12, m * 16); if (e) return e; e = fn_00a40024((void**)&g_015346b8_.m_40, g_015346b8_.m_44 * 3); if (e) return e; e = fn_00a40024((void**)&g_015346b8_.m_28, m * 4); if (e) return e; g_015346b8_.m_8 = 1; g_015346b8_.m_36++; e = stub_00a41c5c(2, 0, fn_00a4322c); if (e) return e; g_015346b8_.m_48 = r; return r; }
// as ._Z10f_00a43094jjjPv 00a43094
