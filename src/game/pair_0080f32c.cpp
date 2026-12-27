#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
static inline bool nob(bool b) { if (b) return false; return true; }
static inline bool nob2(bool b) { return b ? false : true; }
static inline int noi(bool b) { if (b) return 0; return 1; }
extern "C" struct Q { int z; Q* n; char p[9]; u8 f; bool h() const { return f & 2; } bool g() const { return (f & 2) != 0; } }; struct S { char p[6204]; Q* q; }; extern "C" int fn_0080f32c(S* s) { if (!s->q) return 0; if (!(s->q->f & 2)) return 0; if (!s->q->n) return 1; int r = 1; if (s->q->n->f & 2) r = 2; return r; }
