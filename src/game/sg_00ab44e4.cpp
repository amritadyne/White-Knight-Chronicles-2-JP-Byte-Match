#include "wkc2.h"
extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; extern "C" void fn_00ab5c10(void*, const char*, int, const char*, ...);
extern "C" { static int __attribute__((noinline)) stub_00ab4118(void*, int, void*, int, int, int, const char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
int f_00ab44e4(void* a, void* b, int c, int d, int g) { if (g & 19) { if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileslot.c", 1380, "'%s%s' invalid flag (%X)\n", g_014324b0_[0], "StrOpen", g); return -1; } return stub_00ab4118(a, 1, b, c, d, g | 0x10020, "StrOpen"); }
// as ._Z10f_00ab44e4PvS_iii 00ab44e4
