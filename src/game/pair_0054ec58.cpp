#include "wkc2.h"
extern "C" void* fn_00549dd8(void*); extern "C" void* fn_00549e60(void*); extern "C" { static s16 __attribute__((noinline)) stub_0054e9dc(void* p0, void* p1) { s16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" s16 fn_0054ec58(void* s, void* t) { void* r = fn_00549dd8(t); if (!r) r = fn_00549e60(t); return stub_0054e9dc(s, r); }
