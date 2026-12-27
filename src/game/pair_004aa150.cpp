#include "wkc2.h"
extern "C" { static u8 __attribute__((noinline)) stub_004a9e90(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } struct E { char p[20]; }; struct S { char p[20]; u32 n; E* e; };
extern "C" u32 fn_004aa150(S* s) { u32 r = 0; E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (stub_004a9e90(e)) r++; return r; }
