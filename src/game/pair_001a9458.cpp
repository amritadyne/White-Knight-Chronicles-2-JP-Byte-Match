#include "wkc2.h" struct S_0; 
typedef vector float vf; struct S_0 { vf v; char p[36]; int st; }; struct S : S_0 { }; extern "C" bool fn_0006ec68(S_0*, float); extern "C" static void __attribute__((noinline)) stub_001a92a0(S_0* p0, float p1) { __asm__ volatile ("" : : "r"(p0), "f"(p1)); }
extern "C" static void __attribute__((noinline)) stub_001a8d1c(S_0* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_001a8d20(S_0* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_001a9458(S* s, float f) { if (s->st != 6) { if (!fn_0006ec68(s, f)) { s->st = 4; S_0* s_b = s; s_b->v = (vf){0,0,0,0}; } stub_001a92a0(s, f); stub_001a8d1c(s); } }
}
