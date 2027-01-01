#include "wkc2.h"
static const u32 ta[6] = {0, 1, 2, 3, 4, 5}; static const u32 tb[6] = {0, 1, 4, 5, 0, 80};
struct S { char p[216]; u8 k; };
static inline u32 get(const u32* t, u16 i) { return t[i]; }
extern "C" u32 fn_00671e3c(S* s, u16 i) { const u32* t = s->k ? ta : tb; return t[(u16)i]; }
