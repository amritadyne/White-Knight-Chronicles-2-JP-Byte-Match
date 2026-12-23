#include "wkc2.h"
enum E { E0, E1, E2, E9 = 255 }; struct C; struct A { char p[8]; char s[4]; }; struct G { char p[4]; u8 st; char q[7]; C* c; }; extern G g;
extern "C" { const char* fn_00bc9020(A*); const char* fn_00bca9a0(char*); static __attribute__((noinline)) E stub_009a0b98(C* c, const char* s) { E r; __asm__ volatile ("" : "=r"(r) : "r"(c), "r"(s)); return r; }
static __attribute__((noinline)) int stub_0099d530(C* c, int k, const char* s, u8 r) { int q; __asm__ volatile ("" : "=r"(q) : "r"(c), "r"(k), "r"(s), "r"(r)); return q; }
int fn_009a1118(A* a, int n) { const char* t = fn_00bc9020(a); E r = n > 1 ? stub_009a0b98(g.c, fn_00bca9a0(a->s)) : (E)2; stub_0099d530(g.c, 2, t, (u32)(u8)r); g.st = 5; return 1; } }
