#include "wkc2.h"
static inline void cp(char* o, const char* s) { if (*s == '/') *o++ = *s++; while (*s && *s != '/') *o++ = *s++; *o = 0; }
extern "C" { static void __attribute__((noinline)) stub_00aac4b0(int, const char*) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static int __attribute__((noinline)) stub_00aabb8c(int, const char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } static void __attribute__((noinline)) stub_00aabc3c(int, const char*) { __asm__ volatile ("" : : : "memory"); } }
void f_00aac5b8(int d, const char* s) { if (stub_00aabb8c(d, "SetDevicePrefDir")) { char b[512]; const char* p = s; char* o = b;  if (*p == '/') *o++ = *p++; while (*p && *p != '/') *o++ = *p++; *o = 0;  stub_00aabc3c(d, b); stub_00aac4b0(d, p); } }
// as ._Z10f_00aac5b8iPKc 00aac5b8
