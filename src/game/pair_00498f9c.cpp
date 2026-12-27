#include "wkc2.h"
extern int g_00498f9c_0; extern "C" { static void __attribute__((noinline)) stub_00498f40(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } 
extern "C" { static void __attribute__((noinline)) stub_00498f8c(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } 
struct T { float a, b; int c; void init() { a = 0.15f; b = 0.1f; c = 5; } }; struct S { char p[76]; T t; };
extern "C" void fn_00498f9c(S* s) { g_00498f9c_0 = 0; stub_00498f40(s); stub_00498f8c(s); s->t.init(); }
