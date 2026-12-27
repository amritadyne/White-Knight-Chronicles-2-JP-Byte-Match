#include "wkc2.h"
#include "wkc2.h"
struct I; struct T { char z[268]; I* i; }; struct Y { char z[8]; T* t; }; struct G { char z[108]; Y* y; }; extern "C" { extern G* g_014a54b8; void* fn_003a0cac(I*, u32, int); void* fn_003a1398(I*, u32, int); static bool __attribute__((noinline)) stub_00549ca4(void* a, void* b) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(a), "r"(b)); return r; } }
extern "C" int fn_0054a2a0(u32 a, void* b) { I* i = g_014a54b8->y->t->i; void* r = fn_003a0cac(i, a, 3); if (!r) r = fn_003a1398(i, a, 3); if (!r) return 0; return stub_00549ca4(r, b); }
