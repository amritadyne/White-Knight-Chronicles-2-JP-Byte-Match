#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
static inline int bs(int x) { return ((x >> 24) & 0xff) | ((x >> 8) & 0xff00) | ((x << 8) & 0xff0000) | (x << 24); }
static inline int bu(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Nm { u32 m_0; u32 m_4; u32 m_8; char z[12]; s8 m_24, m_25; }; struct Rs { char z[20]; char* m_20; }; extern const char g_012043a0_[]; extern "C" { Rs* fn_00a93b0c(int, const char*); void* fn_00a95188(int, int, int); Nm* fn_00a952ac(int, int, int*); }
static void* __attribute__((noinline)) stub_00a95398(int, int, void*) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
const char* f(int id, int k, int a, int b) { Rs* s = fn_00a93b0c(id, "ReqToName"); if (!s || !s->m_20) return 0; Nm* n; int o; switch (k) { case 0: n = (Nm*)(int)stub_00a95398(id, a, 0); if (!n) return 0; break; case 2: n = (Nm*)(int)fn_00a95188(id, a, b); if (!n) return 0; break; case 1: { int c; n = fn_00a952ac(id, a, &c); if (!n) return 0; for (int i = 0; i < c; i++) { if (n->m_24 <= b && n->m_25 >= b && n->m_4) { o = le(n->m_4); goto x; } n = (Nm*)((char*)n + le(n->m_8)); } return 0; } default: if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxres.c", 1094, "unknown request type (%d)\n", k); return 0; } o = le(n->m_4); if (n->m_4 == 0) return g_012043a0_; x: return (o + s->m_20); }
// as ._Z1fiiii 00a95480
