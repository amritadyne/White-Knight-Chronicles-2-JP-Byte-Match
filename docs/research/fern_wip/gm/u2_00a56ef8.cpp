#include "wkc2.h"
struct Bk { int m[13]; }; struct Qq { char z[20]; u32 m_20h:1, m_20:31; Bk m_24; };
struct Vt { int z[11]; int (*m_44)(void*, int, int, int, Bk*, Bk*, int, const char*, u32); }; extern "C" { extern const Vt g_0135441c_; }
static void* __attribute__((noinline)) stub_00a59c58(void*) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static Qq* __attribute__((noinline)) stub_00a59cc8(void*) { Qq* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(Bk* o, u32 b, void* x) { void* a = stub_00a59c58(x); Qq* q = stub_00a59cc8(x); if (!a) return -21; if (!q) return -21; q->m_20h = 0; q->m_24 = *o; return g_0135441c_.m_44(x, 4, 134, 52, o, o, 0, 0, b); }
// as ._Z1fP2BkjPv 00a56ef8
