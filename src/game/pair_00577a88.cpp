#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" struct C { char c[204]; }; struct B { char c[44]; }; struct K { char p[1396]; B b[40]; C c[40]; }; struct S { K* k; }; extern "C" { void* fn_00bc2f30(void*, int, int); int fn_00bc2fd0(const void*, const void*, int); } extern "C" int fn_00577a88(S* s, int i) { B b; C c; fn_00bc2f30(&c, 0, 204); K* k = s->k; if (fn_00bc2fd0(&c, &k->c[i], 204) != 0) return 0; __builtin_memset(&b, 0, 44); return !id(fn_00bc2fd0(&b, &k->b[i], 44) != 0); }

