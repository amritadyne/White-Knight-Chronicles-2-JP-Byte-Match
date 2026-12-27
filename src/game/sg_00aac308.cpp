#include "wkc2.h"
extern "C" { extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; void fn_00ab5c10(void*, const char*, int, const char*, ...); }
struct Dv_00aac308 { int m_0, m_4; char z[592]; }; struct Gd_00aac308 { int z[2]; Dv_00aac308 m_8[16]; u8 m_9608[16]; }; extern "C" { extern Gd_00aac308 g_0153abe0_; void* fn_00bc8580(void*, const void*, u32); }
extern "C" { static void* __attribute__((noinline)) stub_00aabb8c(int, const char*) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" int  fn_00ab0f9c(int, const char*);
int f_00aac308(const Dv_00aac308* d) { if (!d || (u32)d->m_0 > 15) { if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/filedev.c", 120, "'%sAddDevice' invalid arguments (%X)\n", g_014324b0_[0], d); return 0; } if ((int)stub_00aabb8c(d->m_0, 0)) { if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/filedev.c", 126, "'%sAddDevice' already exist device (%d)\n", g_014324b0_[0], d->m_0); return 0; } if (fn_00ab0f9c(d->m_4, "AddDevice") < 0) return 0; g_0153abe0_.m_8[d->m_0] = *d; g_0153abe0_.m_9608[d->m_0] = 0; return 1; }
// as ._Z10f_00aac308PK11Dv_00aac308 00aac308
