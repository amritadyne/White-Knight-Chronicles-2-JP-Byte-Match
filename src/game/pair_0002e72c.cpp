#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" struct E { int a, b; u16 f; char q[6]; }; struct S { int z; u32 n; char p[16]; E* e; }; extern "C" int fn_0002e72c(S* s) { int c = 0; E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) { if ((e->f & 1) && !(e->f & 2)) c++; } return c; }
