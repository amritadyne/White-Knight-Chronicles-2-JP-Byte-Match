#include "wkc2.h"
struct Q12_00a376f0 { char z[12]; int m_12, m_16, m_20, m_24, m_28; }; struct Cx_00a376f0 { char z[1024]; Q12_00a376f0* m_1024; int m_1028; char y[52]; int m_1084, m_1088; };
struct Hd_00a376f0 { u8 a, b; u16 c, d, e; int f, g; }; struct P76_00a376f0 { Cx_00a376f0* m_0; u8 m_4; int m_8; int m_12[10]; int m_52, m_56, m_60, m_64, m_68; Hd_00a376f0* m_72; }; struct Bu_00a376f0 { char z[48]; } ;
extern "C" { static int __attribute__((noinline)) stub_00a2f928(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" int  fn_00a2e30c(Cx_00a376f0*, int*);
extern "C" { static int __attribute__((noinline)) stub_00a343e4(P76_00a376f0*, Bu_00a376f0*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void f_00a376f0(Cx_00a376f0* c, int a, int b) { if (c->m_1028 == 256) return; Q12_00a376f0* q = c->m_1024; if (!q) return; Hd_00a376f0 h; Bu_00a376f0 u; P76_00a376f0 s; h.b = stub_00a2f928(c->m_1028); h.a = q->m_12; h.c = q->m_16; h.d = q->m_20; h.f = q->m_28; h.g = c->m_1088; h.e = b; __builtin_memset(&s, 0, 76); s.m_0 = c; s.m_4 = 80; s.m_12[0] = a; s.m_8 = 22; s.m_52 = c->m_1084; s.m_56 = 16; s.m_72 = &h; if (a == -1) fn_00a2e30c(c, s.m_12); stub_00a343e4(&s, &u, 0); }
// as ._Z10f_00a376f0P11Cx_00a376f0ii 00a376f0
