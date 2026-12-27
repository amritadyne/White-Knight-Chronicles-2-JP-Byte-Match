#include "wkc2.h"
static inline u32 sh(u32 v, int n) { while (v && n--) v >>= 1; return v; }
struct S { char p[20]; u32 f; };
extern "C" u64 fn_00449a1c(S* s) { return (u8)sh(s->f & 0xf0, 4); }
