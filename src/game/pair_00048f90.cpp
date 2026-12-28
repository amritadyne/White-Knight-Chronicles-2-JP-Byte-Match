#include "wkc2.h"
struct R { int x, y, w, h; };
extern "C" {
extern "C" void fn_00048f90(void* z, R* r, u32 w, u32 h, u16* x, u16* y) { *x += r->x; *x = r->w / 2 - w / 2; *y += r->y; *y = r->h / 2 - h / 2; *y = r->h / 2 - h / 2; *x += r->x; *y += r->y; }
}
