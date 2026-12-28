// flags: -O2
#include "wkc2.h"
struct Th { int z; Th* m_4; volatile int m_8; char y[6]; s16 m_18; char x[3]; u8 m_23; int w; int m_28; int m_32; }; struct Gg { int z[2]; Th* m_8; }; extern "C" { extern Gg g_01534a84_[]; Th* fn_00a799c0(int, const char*); }
static void __attribute__((noinline)) stub_00a92520() { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00a91634() { __asm__ volatile ("" : : : "memory"); }
int f(int k) { Th* t = fn_00a799c0(k, "PollUsing"); u32 h__ = (u32)t; int r = 0; if (((Th*)h__)) { int lo = ((Th*)h__)->m_28, hi = lo + ((Th*)h__)->m_32; stub_00a92520(); for (Th* q = g_01534a84_->m_8; q->m_8 >= 0; q = q->m_4) { if (((Th*)h__) != q && ((Th*)h__)->m_18 != q->m_8) { int a = q->m_28, e = a + q->m_32; if (((lo <= a && hi > a) || (lo >= a && e > lo)) && q->m_23) { r = 0; goto dn; } } } r = 1; ((Th*)h__)->m_23 = 1; dn: stub_00a91634(); } return r; }
// as ._Z1fi 00a7a020
