#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[4972]; bool a; char p1[31]; void (*f)(); char p2[162]; u8 b, c; int st; };
extern "C" { static void __attribute__((noinline)) stub_00127ca4(S* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" { void fn_00127be8(); int fn_01059008(int, void (*)(), S*); int fn_01058648(int*); void fn_01058d88(int); }
extern "C" int fn_00128ce0(S* s) { s->a = 0; int r = fn_01059008(1, fn_00127be8, s); if (0 > r) { stub_00127ca4(s, r, 4203); s->st = 0; return 7; } int p[3]; p[0] = 12; p[1] = 1; p[2] = 0; r = fn_01058648(p); if (r < 0) { stub_00127ca4(s, r, 0); fn_01058d88(1); s->st = 0; return 4; } if (s->f != 0) s->f(); s->b = 0; s->c = 0; s->st = 2; return 0;}
