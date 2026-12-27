#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" struct P { char z[5]; u8 b5, b6, b7, b8, b9; }; struct S { P* p; u8 b4, b5, b6; }; extern "C" int fn_005c3ea8(S* s) { P* p = s->p; if (!p || p->b7 != s->b4) return 0; if (p->b8 && !s->b5) return 0; return !ne(p->b9, s->b6); }
