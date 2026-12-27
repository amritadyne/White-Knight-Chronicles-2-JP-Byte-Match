#include "wkc2.h"
extern "C" void fn_00aa5d44(u32, const char*, int, const char*, const char*, int); extern u32 g_0141b690_[1], g_01431570_[1]; struct Gb_00a7b77c { u32 z[5]; void** m_20; int m_24; }; extern Gb_00a7b77c g_01534ab0_;
void* f_00a7b77c(int id, const char* n) { if (id >= 0 && id <= g_01534ab0_.m_24 - 1) { void* b = g_01534ab0_.m_20[id]; if (b) return b; } if (n && (g_0141b690_[0] & 2)) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxbus.c", 158, "sgxBus%s unknown ID (%d)\n", n, id); return 0; }
// as ._Z10f_00a7b77ciPKc 00a7b77c
