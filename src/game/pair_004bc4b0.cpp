#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" int fn_004bc4b0(void* a, u32 b, u32 c) { if (!a) return 0; return !id((c & b) != 0); }
