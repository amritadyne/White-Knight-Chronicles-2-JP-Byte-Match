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
extern "C" struct Q { u32 m; u16 k; }; struct S { int z; Q* q; }; extern "C" { u16 fn_00bc6b90(); void fn_00bc6ba0(); } extern "C" int fn_00410b80(S* s) { if (s->q->m != 0x12345678) return 0; u32 k = s->q->k; if ((fn_00bc6b90() & 0xffffu) >= k) { fn_00bc6ba0(); return 1; } if (s->q->k != 3) return 0; return NO((u16)fn_00bc6b90() != 4); }
