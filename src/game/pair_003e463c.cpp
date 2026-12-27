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
extern "C" struct S { char p[8]; u16 n; char q[6]; u32* a; u16 c; }; static inline int fb(u32 v, int r) { if (v & 0xffff0000) v >>= 16; else r += 16; if (v & 0xff00) v >>= 8; else r += 8; if (v & 0xf0) v >>= 4; else r += 4; if (v & 0xc) v >>= 2; else r += 2; if (!(v & 2)) r++; return r; } extern "C" int fn_003e463c(S* s) { u32* a = s->a; for (u32 i = 0; i < s->c; i++, a++) { u32 v = ~*a; if (v) { int r = i * 32; r = fb(v, r); if (s->n > (u32)r) return (s16)r; return -1; } } return -1; }

