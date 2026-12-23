#include "wkc2_ref.h"

struct X { char p[12]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
struct M1 { int a[10]; void cl() { a[0] = 0; a[1] = 0; a[2] = 0; a[3] = 0; a[4] = 0; a[5] = 0; a[6] = 0; a[7] = 0; a[8] = 0; a[9] = 0; } };
extern "C" { float fn_005a2b4c(int); X fn_005526b4(); void fn_00557578(X*, int); }
extern "C" void fn_005b6fbc(void*, M1** m) { float f = fn_005a2b4c((*m)->a[2]); X x = fn_005526b4(); if (!fn_0055b318(&x) || f >= 1.5f) { M1* q = *m; q->cl(); if (fn_0055b318(&x)) fn_00557578(&x, 0); } else fn_00557578(&x, 1); }
// as .fn_005b6fbc 005b6fbc
