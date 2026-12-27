#include "wkc2.h"
struct Cv { int z4[4]; long long z8[2]; }; struct Rq { u32 q[10]; }; extern "C" { int fn_00aac920(Cv*, const char*); void fn_00aae8bc(Cv*); void fn_00aac6b4(Cv*); void fn_00aac898(Cv*); void fn_00ab0aa4(); }
static void __attribute__((noinline)) stub_00ab0d38(Cv*, int, int, int, int, Rq*, void (*)()) { __asm__ volatile ("" : : : "memory"); }
long long f(int a, int b, int c, int d, Rq* q) { Cv s; Cv* p = &s; long long r = -1; if (fn_00aac920(p, "sgs-file-rsema")) { fn_00aae8bc(p); stub_00ab0d38(p, a, b, c, d, q, fn_00ab0aa4); fn_00aac6b4(p); fn_00aac898(p); r = s.z8[0]; } return r; }
// as ._Z1fiiiiP2Rq 00ab0ecc
