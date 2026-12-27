#include "wkc2.h"
struct Ht_00a3bc20; struct Pq_00a3bc20 { char z[1028]; u32 m_1028; int y[2]; Ht_00a3bc20* m_1040; char x[24]; u32 m_1068; char w[56]; int m_1128; };
extern "C" { int fn_00a44a94(u32); int fn_00a46218(u32, u32, Ht_00a3bc20*); int fn_00a460f0(u32, Ht_00a3bc20*); }
extern "C" { static u32 __attribute__((noinline)) stub_00a3ba78(Pq_00a3bc20*, u32, int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a3bc20(Pq_00a3bc20* p, u32 h) { if (!p) return 3; if (p->m_1128 && (p->m_1068 & 1) && fn_00a44a94(h)) { if (fn_00a46218(h, p->m_1028, p->m_1040) == 1 || fn_00a460f0(h, p->m_1040) == 1) return stub_00a3ba78(p, h, 3); } return 1000; }
// as ._Z10f_00a3bc20P11Pq_00a3bc20j 00a3bc20
