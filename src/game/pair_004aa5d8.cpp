#include "wkc2.h"
extern "C" { static u8 __attribute__((noinline)) stub_004aa3bc(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } struct E { char p[24]; }; struct S { char p[8]; u32 n; E* e; };
extern "C" u32 fn_004aa5d8(S* s) { u32 r = 0; E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (stub_004aa3bc(e)) r++; return r; }
