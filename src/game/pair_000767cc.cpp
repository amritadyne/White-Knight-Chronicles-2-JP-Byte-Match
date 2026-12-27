#include "wkc2.h"
extern "C" void fn_00bc3970(const char*, u32, void*); extern "C" u32 fn_00bc2f00(const char*); 
extern "C" void* fn_000767cc(void* s, const char* p, int n) { fn_00bc3970(p, n < 0 ? fn_00bc2f00(p) : (u32)n, s); return s; }
