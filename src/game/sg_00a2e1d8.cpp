#include "wkc2.h"
struct Kn_00a2e1d8 { char z[12]; int m_12; char y[16]; int m_32; }; struct Cx_00a2e1d8 { Kn_00a2e1d8* m_0[256]; Kn_00a2e1d8* m_1024; char z[56]; int m_1084; }; struct Fs_00a2e1d8 { int m_0; int m_4[9]; int m_40; };
extern "C" { static void __attribute__((noinline)) stub_00a2dd4c(int*, int) { __asm__ volatile ("" : : : "memory"); } }
u32 f_00a2e1d8(Cx_00a2e1d8* c, Fs_00a2e1d8* o) { if (!c || !o) return 3; o->m_0 = 256; o->m_4[0] = 0; o->m_4[1] = 0; o->m_4[2] = 0; o->m_4[3] = 0; o->m_4[4] = 0; o->m_4[5] = 0; o->m_4[6] = 0; o->m_4[7] = 0; o->m_4[8] = 0; o->m_40 = 0; o->m_40 = c->m_1084; for (int i = 0; i < c->m_1084; i++) { Kn_00a2e1d8* k = c->m_0[i]; if (c->m_1024 != k && k && k->m_32 && (u32)(k->m_12 - 4) <= 1) stub_00a2dd4c(o->m_4, i); } return 0; }
// as ._Z10f_00a2e1d8P11Cx_00a2e1d8P11Fs_00a2e1d8 00a2e1d8
