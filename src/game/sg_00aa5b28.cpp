#include "wkc2.h"
typedef __builtin_va_list va; extern "C" { int fn_01056944(char*, const char*, va); extern void (*g_01431574_[])(const char*); }
void f_00aa5b28(const char* p, ...) { char b[1024]; va v; __builtin_va_start(v, p); fn_01056944(b, p, v); __builtin_va_end(v); g_01431574_[0](b); }
// as ._Z10f_00aa5b28PKcz 00aa5b28
