#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct G2 { char p[272]; void* o; }; struct G1 { int a, b; G2* g; }; struct G { char p[108]; G1* r; }; extern G* g_014a54b8; void fn_000c09dc(void*, int, int, int, int, int); void fn_0040289c(void*, int, int);int __attribute__((noinline)) stub_002e3da4(void* a) { g_any++; return g_any; }
void __attribute__((noinline)) stub_002eb75c(int a) { g_any++; }
void __attribute__((noinline)) stub_002eb664(int a) { g_any++; }
void __attribute__((noinline)) stub_002eb4d4(int a) { g_any++; }
void __attribute__((noinline)) stub_002eb448(int a) { g_any++; }
void __attribute__((noinline)) stub_002eb31c(int a) { g_any++; }
void __attribute__((noinline)) stub_002eb2b8(int a) { g_any++; }
void __attribute__((noinline)) stub_002eb22c(int a) { g_any++; }
void __attribute__((noinline)) stub_002eb178(int a) { g_any++; }
void __attribute__((noinline)) stub_002eb100(int a) { g_any++; }
void __attribute__((noinline)) stub_002eb088(int a) { g_any++; }
void __attribute__((noinline)) stub_002ea8e0(int a) { g_any++; }
void __attribute__((noinline)) stub_002ea828(int a) { g_any++; }
void __attribute__((noinline)) stub_002ea778(int a) { g_any++; }
void __attribute__((noinline)) stub_002ead20(int a) { g_any++; }
void __attribute__((noinline)) stub_002eac44(int a) { g_any++; }
void __attribute__((noinline)) stub_002eab8c(int a) { g_any++; }
void __attribute__((noinline)) stub_002eaaec(int a) { g_any++; }
void __attribute__((noinline)) stub_002eaa88(int a) { g_any++; }
void __attribute__((noinline)) stub_002eaa24(int a) { g_any++; }
void __attribute__((noinline)) stub_002ea998(int a) { g_any++; }
void __attribute__((noinline)) stub_002ea7f0(int a) { g_any++; }
void __attribute__((noinline)) stub_002ea740(int a) { g_any++; }
void __attribute__((noinline)) stub_002eb950(int a) { g_any++; }
void __attribute__((noinline)) stub_002eaefc(int a) { g_any++; }
void __attribute__((noinline)) stub_002ea5b4(int a) { g_any++; }
void __attribute__((noinline)) stub_002ea504(int a) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct A { char p[276]; u16 h276, h278; char q[50]; u16 h330; char r[36]; int k368; };
inline void go(A* a, void* o, int x, int y) { if (a->h278 != 321) fn_0040289c(o, x, y); }
extern "C" int fn_002ec674(A* a) { a->h276 = 343; a->h330 = 7200; a->k368 = stub_002e3da4(a); stub_002eb75c(2); stub_002eb664(2); stub_002eb4d4(2); stub_002eb448(2); stub_002eb31c(2); stub_002eb2b8(2); stub_002eb22c(2); stub_002eb178(2); stub_002eb100(2); stub_002eb088(2); stub_002ea8e0(0); stub_002ea828(0); stub_002ea778(0); stub_002ead20(2); stub_002eac44(0); stub_002eab8c(0); stub_002eaaec(3); stub_002eaa88(0); stub_002eaa24(0); stub_002ea998(0); stub_002ea7f0(2); stub_002ea740(0); stub_002eb950(0); stub_002eaefc(2); stub_002ea5b4(0); stub_002ea504(0); if (a->h278 == 321) fn_000c09dc(a, 32, 30101, 0, 0, 5); G1* g = g_014a54b8->r; if (g) { void* o = g->g->o; if (a->h278 != 321) fn_0040289c(o, 0, 3); } return 1; }
