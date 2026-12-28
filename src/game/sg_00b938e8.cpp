#include "wkc2.h"
extern "C" u32 fn_00b938e8(const char* s, const char* r) { const char* p = s; for (; *p; ++p) for (const char* q = r; *q; ++q) if (*q == *p) return p - s; return p - s; }
// as .fn_00b938e8 00b938e8
