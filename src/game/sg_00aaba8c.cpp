#include "wkc2.h"
struct Dx_00aaba8c { int m_0; char z[596]; }; struct Gx_00aaba8c { int a, b; Dx_00aaba8c m_8[16]; u8 m_9608[16]; }; extern Gx_00aaba8c g_0153abe0_; extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; extern "C" { void fn_00ab5c10(void*, const char*, int, const char*, ...); void* memset(void*, int, unsigned long); void* fn_00aabb8c(int, const char*); }
extern "C" { static int __attribute__((noinline)) stub_00aab858() { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
int f_00aaba8c(int id, const char* n) { if (id == -1) id = stub_00aab858(); if (id >= 0 && id <= 15 && g_0153abe0_.m_8[id].m_0 >= 0) return id; if (n && (g_0141c3d0_[0] & 1)) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/filedev.c", 83, "'%s%s' unknown device ID (%d)\n", g_014324b0_[0], n, id); return -1; }
// as ._Z10f_00aaba8ciPKc 00aaba8c
