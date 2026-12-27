extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_0054b1b4 { char p[16]; X_0054b1b4() __asm__("fn_00556538"); X_0054b1b4(const X_0054b1b4&); ~X_0054b1b4() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
extern "C" X_0054b1b4 fn_00552830(void*);
extern "C" u16 fn_00559934(void*);
extern "C" u8 __attribute__((noinline)) stub_0054b094(u16 k, u8 b) { stub_any(); return 0; }
extern "C" int fn_0054b1b4(void* a, u8 b) { X_0054b1b4 x = fn_00552830(a); if (fn_0055b318(&x)) return stub_0054b094(fn_00559934(&x), b); return 0; }
// as .fn_0054b1b4 0054b1b4
