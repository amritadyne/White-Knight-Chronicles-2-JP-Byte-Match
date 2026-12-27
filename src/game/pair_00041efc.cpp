#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_00041eb4(char a0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; } }
struct S { char* p; int n, i; };
static inline bool end(int n, int i) { return i >= n ? true : false; }
extern "C" u64 fn_00041efc(S* s) { int i = s->i; int n = s->n; char* p = s->p; for (; i < n; i++) if (stub_00041eb4(p[i])) break; s->i = i; return !end(n, i); }
