#include "wkc2.h"
struct Dx { int m_0; char z[596]; }; struct Gx { int a, b; Dx m_8[16]; u8 m_9608[16]; }; extern Gx g_0153abe0_; extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; extern "C" { void fn_00ab5c10(void*, const char*, int, const char*, ...); void* memset(void*, int, unsigned long); void* fn_00aabb8c(int, const char*); }
static void* __attribute__((noinline)) stub_00aabb8c(int, const char*) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00aac0d0(int) { __asm__ volatile ("" : : : "memory"); }
void f(u32 i) { if (i <= 15 && fn_00aabb8c(i, 0)) { stub_00aac0d0(i); memset(&g_0153abe0_.m_8[i], 0, 600); g_0153abe0_.m_8[i].m_0 = -1; g_0153abe0_.m_9608[i] = 0; } }
// as ._Z1fj 00aac1c4
