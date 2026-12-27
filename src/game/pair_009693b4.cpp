#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_00965e9c(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } 
extern "C" { static void __attribute__((noinline)) stub_00967c70(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } 
extern "C" { static void __attribute__((noinline)) stub_00966314(void* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } struct T { int a; }; struct S { char p[80]; T t; };
extern "C" void fn_009693b4(S* s) { stub_00965e9c(s); stub_00967c70(s); T* t = &s->t; u32 i = 0; do stub_00966314(t, i); while (i++ != 3); }
