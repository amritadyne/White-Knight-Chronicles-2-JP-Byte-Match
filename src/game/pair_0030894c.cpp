#include "wkc2.h"
extern "C" { static u8 __attribute__((noinline)) stub_002ea03c(void* a0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_002e4814(void* a0) { __asm__ volatile ("" : : "r"(a0)); } }
extern "C" { static void* __attribute__((noinline)) stub_002e4124(void* a0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00307650(void* a0) { __asm__ volatile ("" : : "r"(a0)); } }
extern "C" { static void __attribute__((noinline)) stub_002e829c(void* a, int b, int c) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c)); } }
struct T { char z[6]; u16 a; bool b, c; }; extern "C" { u8 fn_00320950(void*); u8 fn_00321df4(void*); u8 fn_00321cb4(void*); }
extern "C" void fn_0030894c(void* s, int, T* t) { if (stub_002ea03c(s)) { stub_002e4814(s); t->a = 3280; t->b = 0; t->c = 0;} else { void* w = stub_002e4124(s); if (fn_00320950(w) || fn_00321df4(w) || fn_00321cb4(w)) stub_00307650(s); stub_002e4814(s); stub_002e829c(s, 0, 0); } }
