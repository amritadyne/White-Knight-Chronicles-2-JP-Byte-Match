#include "wkc2.h"
static u32 __attribute__((noinline)) stub_00aa56f0(const char*, char*, const char*, const char*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static const char d_[] = ";\n"; static const char e_[] = "\r\t ";
static inline const char* t2(const char* b, char* c) { return (const char*)stub_00aa56f0(b, c, d_, e_); }
static inline const char* t3(const char* b, char* c) { do { b = (const char*)stub_00aa56f0(b, c, d_, e_); } while (*b && !*c); return b; }
const char* f(const char* s, char* o) { return t3(s, o); }
// as ._Z1fPKcPc 00aa5934
