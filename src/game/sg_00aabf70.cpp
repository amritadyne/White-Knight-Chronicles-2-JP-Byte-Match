#include "wkc2.h"
typedef long long s64; struct Dy_00aabf70; struct Rq_00aabf70 { u8 m_0, m_1, m_2, m_3; int z[9]; }; typedef s64 (*Pf)(Dy_00aabf70*, int, Rq_00aabf70*); struct Dy_00aabf70 { char z[540]; Pf m_540[15]; }; extern "C" { static Dy_00aabf70* __attribute__((noinline)) stub_00aabb8c(int, const char*) { Dy_00aabf70* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
s64 f_00aabf70(int id, u32 op, Rq_00aabf70* q) { Dy_00aabf70* d = stub_00aabb8c(id, "CallDeviceProc"); if (!d || op > 14) return -1; Rq_00aabf70 t; if (!q) { __builtin_memset(&t, 0, 40); q = &t; t.m_0 = id; t.m_3 = op; } if (!d->m_540[op]) return 0; return d->m_540[op](d, op, q); }
// as ._Z10f_00aabf70ijP11Rq_00aabf70 00aabf70
