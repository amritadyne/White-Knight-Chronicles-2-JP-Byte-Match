#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" struct S { char p[3]; u8 k; }; extern "C" u32 fn_0028108c(S* s) { return !id(s->k != 0) ? 3 : 0; }
