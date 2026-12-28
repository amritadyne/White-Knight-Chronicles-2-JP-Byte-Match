#include "wkc2.h"
struct N { u32 z; float x, y; char p[36]; int id; u32 k; union { N* up; char up__[4]; }; };
extern "C" {
extern "C" void fn_00048be8(void* s, N* n, float* x, float* y) { if (n->up && n->up->id != -1) { fn_00048be8(s, n->up, x, y); *x += n->x; *y += n->y; } else { *x = n->x; *y = n->y; } }
}
