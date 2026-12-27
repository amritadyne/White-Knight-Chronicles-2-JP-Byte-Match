#include "wkc2.h"
extern "C" bool fn_00bc8c60(const char*, const char*);
extern "C" int fn_008e5210(const char* s, int, const char* p) { if (!p) return 1; return fn_00bc8c60(p, s) ? 2 : 3; }
