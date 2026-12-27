#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" int fn_00318700(void*, u32 h) { if (!h) return 0; return !id((h & 0xf0000000) != 0x10000000); }
