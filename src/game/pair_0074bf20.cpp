#include "wkc2.h"
static inline bool id(bool b) { return b; }
static inline int no(bool b) { return b ? 0 : 1; }
#define NO(x) (id(x) ? 0 : 1)
extern "C" extern "C" { static u8 __attribute__((noinline)) stub_0074be7c(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }struct S { char p0[732]; u16 n; char p1[37018]; u8 b; char p2[11]; u16 c; char p3[6]; u16 d; char p4[75042]; u8 e; }; extern "C" int fn_0074bf20(S* s) { if (stub_0074be7c(s) && s->d <= 99 && s->b && s->e && s->n == 0) return NO(s->c != 0); return 0; }
