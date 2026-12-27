#include "wkc2.h"
static inline bool NOTZ(u32 b) { return b != 0; } struct S { char z[24]; void* p; char z1[260]; int k; bool chk(u32 a, u32 b) { if (!a) return false; if (b == 0) return false; return k == 3; } }; extern "C" u8 fn_0014b764(void*, u32, u32); 
extern "C" int fn_001502d0(S* s, u32 a, u64 b) { if (a && NOTZ(b)) { if (s->k == 3) return fn_0014b764(s->p, a, b); } return 0; }
