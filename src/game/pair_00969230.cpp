#include "wkc2.h"
extern "C" { void fn_00bccc40(void*, void*, int); static void __attribute__((noinline)) stub_009691c8(void* p) { __asm__ volatile ("" : : "r"(p)); }
struct E { char b[264]; }; struct A { void* heap; E* arr; int n; };
extern "C" int fn_00969230(A* a) { void* heap = a->heap; if (heap) { E* p = a->arr; if (p) { for (int i = 0; i < a->n; i++) stub_009691c8(&a->arr[i]); fn_00bccc40(heap, a->arr, 1); a->arr = 0; a->n = 0; return 1; } } return 0; } }
