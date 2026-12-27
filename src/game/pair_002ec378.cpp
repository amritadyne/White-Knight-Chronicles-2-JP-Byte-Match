#include "wkc2.h"
extern "C" { extern u32 g_any; struct A;
int __attribute__((noinline)) stub_002e4124(A* a) { g_any++; return g_any; }
void __attribute__((noinline)) stub_002eb75c(int) { g_any++; }
void __attribute__((noinline)) stub_002eb664(int) { g_any++; }
void __attribute__((noinline)) stub_002eb4d4(int) { g_any++; }
void __attribute__((noinline)) stub_002eb448(int) { g_any++; }
void __attribute__((noinline)) stub_002eb22c(int) { g_any++; }
void __attribute__((noinline)) stub_002eb178(int) { g_any++; }
void __attribute__((noinline)) stub_002eb100(int) { g_any++; }
void __attribute__((noinline)) stub_002eb088(int) { g_any++; }
void __attribute__((noinline)) stub_002ea8e0(int) { g_any++; }
void __attribute__((noinline)) stub_002ea828(int) { g_any++; }
void __attribute__((noinline)) stub_002ea778(int) { g_any++; }
void __attribute__((noinline)) stub_002ead20(int) { g_any++; }
void __attribute__((noinline)) stub_002eac44(int) { g_any++; }
void __attribute__((noinline)) stub_002eab8c(int) { g_any++; }
void __attribute__((noinline)) stub_002eaaec(int) { g_any++; }
void __attribute__((noinline)) stub_002eaa88(int) { g_any++; }
void __attribute__((noinline)) stub_002eaa24(int) { g_any++; }
void __attribute__((noinline)) stub_002ea998(int) { g_any++; }
void __attribute__((noinline)) stub_002ea7f0(int) { g_any++; }
void __attribute__((noinline)) stub_002ea740(int) { g_any++; }
void __attribute__((noinline)) stub_002eb950(int) { g_any++; }
void __attribute__((noinline)) stub_002eafec(int) { g_any++; }
void __attribute__((noinline)) stub_002ea5b4(int) { g_any++; }
void __attribute__((noinline)) stub_002ea504(int) { g_any++; }
struct A { char p[276]; u16 x; char q[52]; u16 y; char r[36]; int z; };
extern "C" int fn_002ec378(A* a) { a->x = 303; a->y = 3250; a->z = stub_002e4124(a); stub_002eb75c(1); stub_002eb664(1); stub_002eb4d4(1); stub_002eb448(0); stub_002eb22c(1); stub_002eb178(1); stub_002eb100(1); stub_002eb088(1); stub_002ea8e0(1); stub_002ea828(0); stub_002ea778(1); stub_002ead20(0); stub_002eac44(0); stub_002eab8c(0); stub_002eaaec(3); stub_002eaa88(0); stub_002eaa24(0); stub_002ea998(0); stub_002ea7f0(0); stub_002ea740(0); stub_002eb950(0); stub_002eafec(0); stub_002ea5b4(0); stub_002ea504(0); return 1; } }
