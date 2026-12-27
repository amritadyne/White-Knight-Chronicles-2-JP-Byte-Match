#include "wkc2.h"
struct Cv_00ab0ecc { int z4[4]; long long z8[2]; }; struct Rq_00ab0ecc { u32 q[10]; }; extern "C" { int fn_00aac920(Cv_00ab0ecc*, const char*); void fn_00aae8bc(Cv_00ab0ecc*); void fn_00aac6b4(Cv_00ab0ecc*); void fn_00aac898(Cv_00ab0ecc*); void fn_00ab0aa4(); }
extern "C" { static void __attribute__((noinline)) stub_00ab0d38(Cv_00ab0ecc*, int, int, int, int, Rq_00ab0ecc*, void (*)()) { __asm__ volatile ("" : : : "memory"); } }
long long f_00ab0ecc(int a, int b, int c, int d, Rq_00ab0ecc* q) { Cv_00ab0ecc s; Cv_00ab0ecc* p = &s; long long r = -1; if (fn_00aac920(p, "sgs-file-rsema")) { fn_00aae8bc(p); stub_00ab0d38(p, a, b, c, d, q, fn_00ab0aa4); fn_00aac6b4(p); fn_00aac898(p); r = s.z8[0]; } return r; }
// as ._Z10f_00ab0ecciiiiP11Rq_00ab0ecc 00ab0ecc
