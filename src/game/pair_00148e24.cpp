#include "wkc2.h"
struct R { int st; int e4; int id; char p[492]; int e; }; struct S { int st, k; int a, b; R* r; }; extern "C" int fn_01057fa8(int);
extern "C" { static void __attribute__((noinline)) stub_001480cc(S* a0) { __asm__ volatile ("" : : "r"(a0)); } }
extern "C" int fn_00148e24(S* s) { R* r = s->r; if (r) { if (r->st == 1) { int e = fn_01057fa8(r->id); if (e < 0) { r->e = e; r->st = 2; } else { r->st = 2; r->e4 = 0; r->e = 0x8002a109; } } stub_001480cc(s); } s->st = 2; s->k = 2;}
