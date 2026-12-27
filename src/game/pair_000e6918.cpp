#include "wkc2.h"
struct P2 { int a, b;  };extern "C" __attribute__((noinline)) void stub_000e68b0(void* s, P2 p) { asm volatile("" : : "r"(&p), "r"(s)); }
extern "C" __attribute__((noinline)) void stub_000e6848(void* s, P2 p) { asm volatile("" : : "r"(&p), "r"(s)); }
extern "C" { static void __attribute__((noinline)) stub_000e67fc(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } 
extern "C" { static void __attribute__((noinline)) stub_000e67b0(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } 
extern "C" int fn_000e6918(void* s) { P2 a = {0, 0}; stub_000e68b0(s, a); P2 b = {0, 0}; stub_000e6848(s, b); stub_000e67fc(s, 0); stub_000e67b0(s, 0); return 0; }
