#include "wkc2.h"
typedef long long s64; struct Dy; struct Rq { u8 m_0, m_1, m_2, m_3; int z[9]; } __attribute__((aligned(16))); typedef int (*Pf)(Dy*, int, Rq*); struct Dy { char z[540]; Pf m_540[15]; }; extern "C" Dy* fn_00aabb8c(int, const char*);
s64 f(int id, u32 op, Rq* q) { Dy* d = fn_00aabb8c(id, "CallDeviceProc"); if (!d || op > 14) return -1; Rq t __attribute__((aligned(16))); if (!q) { __builtin_memset(&t, 0, 40); q = &t; t.m_0 = id; t.m_3 = op; } if (!d->m_540[op]) return 0; return d->m_540[op](d, op, q); }
// as ._Z1fijP2Rq 00aabf70
