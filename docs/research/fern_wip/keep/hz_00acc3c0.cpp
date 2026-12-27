#include "wkc2.h"
typedef u8 V16 __attribute__((vector_size(16)));
struct At { int a, b, c; int y; s64 d; int e; void st(const At& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; } };
static int __attribute__((noinline)) stub_00aceee0(s64) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" { extern At g_0153d210_; } struct Op { int m_0;  int m_4; u32 m_8; int m_12; At m_16; s64 m_48, m_56, m_64, m_72; void* m_80; u16 m_84; Op() { m_80 = 0; m_84 = 0; __builtin_memset(this, 0, 80); m_8 = 0; } };
struct Cx { int m_0; char z[32]; Op* m_36; char y[24]; };
struct Ga { volatile u32 m_0; int m_4; At m_8; }; extern "C" { extern Ga g_0153d208_; extern At g_0153d210_; }
struct Tx { char z[36]; Op* m_36; }; struct Fd { char z[36]; Op* m_36; };
extern "C" int fn_00acc2d0(void*, Fd*, void*, void*, void*);
int f(void* p, Fd* f, void* b, void* c, void* d, void* e) { Op o; o.m_12 = stub_00aceee0(0); o.m_8 = (u32)d; o.m_16.st(g_0153d210_); o.m_0 = 8; o.m_12 = stub_00aceee0((u32)d); Op* s = f->m_36; o.m_80 = e; f->m_36 = &o; fn_00acc2d0(p, f, b, c, (void*)o.m_8); f->m_36 = s; return o.m_4; }
// as ._Z1fPvP2FdS_S_S_S_ 00acc3c0
