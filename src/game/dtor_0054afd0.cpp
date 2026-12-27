extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_0054afd0 { char p[16]; X_0054afd0(); X_0054afd0(const X_0054afd0&); ~X_0054afd0() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
extern "C" X_0054afd0 fn_005526b4();
extern "C" void* __attribute__((noinline)) stub_00549eb8(void* p0) { stub_any(); return 0; }
extern "C" u16 __attribute__((noinline)) stub_005496f4(void* p0) { stub_any(); return 0; }
extern "C" int fn_0054afd0() { X_0054afd0 x = fn_005526b4(); if (fn_0055b318(&x)) return stub_005496f4(stub_00549eb8(&x)); return 0; }
// as .fn_0054afd0 0054afd0
