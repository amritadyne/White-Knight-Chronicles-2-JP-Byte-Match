#include "wkc2.h"
extern "C" void fn_00bcdc90(const char*, __builtin_va_list); extern u8 g_00a02dd0_0;
extern "C" void fn_00a02dd0(void* z, const char* s, ...) { if (g_00a02dd0_0) return; __builtin_va_list a; __builtin_va_start(a, s); fn_00bcdc90(s, a); __builtin_va_end(a); }
