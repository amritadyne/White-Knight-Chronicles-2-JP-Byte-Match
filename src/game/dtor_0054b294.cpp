extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_0054b294 { char p[16]; X_0054b294() __asm__("fn_00556538"); X_0054b294(const X_0054b294&); ~X_0054b294() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
extern "C" X_0054b294 fn_005526b4();
extern "C" void* __attribute__((noinline)) stub_00549eb8(void* k) { stub_any(); return 0; }
extern "C" u8 __attribute__((noinline)) stub_00549830(void* k, u8 b) { stub_any(); return 0; }
extern "C" int fn_0054b294(u8 b) { X_0054b294 x = fn_005526b4(); if (fn_0055b318(&x)) return stub_00549830(stub_00549eb8(&x), b); return 0; }
// as .fn_0054b294 0054b294
