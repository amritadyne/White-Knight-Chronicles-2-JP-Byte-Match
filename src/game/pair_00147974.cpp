#include "wkc2.h"
struct R { int st; int id; int z; int e; }; struct S { int st, k; int a; R* r; }; extern "C" int fn_01057ae8(int);
extern "C" { static void __attribute__((noinline)) stub_00147510(S* a0) { __asm__ volatile ("" : : "r"(a0)); } }
extern "C" int fn_00147974(S* s) { R* r = s->r; if (r) { if (r->st == 1) { int e = fn_01057ae8(r->id); if (e < 0) { r->e = e; r->st = 2; } else { r->st = 2; r->e = 0x8002a109;} } stub_00147510(s); } s->st = 2; s->k = 2;}
