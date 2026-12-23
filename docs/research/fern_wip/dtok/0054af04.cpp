extern "C" void stub_any();
#include "wkc2_ref.h"

struct X { char p[16]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
extern "C" X fn_00552830(void*);
extern "C" u16 fn_00559934(void*);
extern "C" u16 __attribute__((noinline)) stub_0054ae24(u16 k) { stub_any(); return 0; }
extern "C" int fn_0054af04(void* a) { X x = fn_00552830(a); if (fn_0055b318(&x)) return stub_0054ae24(fn_00559934(&x)); return 0; }
// as .fn_0054af04 0054af04
