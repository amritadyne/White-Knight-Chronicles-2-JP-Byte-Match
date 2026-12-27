#include "wkc2.h"
typedef __builtin_va_list va; extern "C" { int fn_01056944(char*, const char*, va); extern void (*g_01431574_[])(const char*); }
void f(const char* p, ...) { char b[1024]; va v; __builtin_va_start(v, p); fn_01056944(b, p, v); __builtin_va_end(v); g_01431574_[0](b); }
// as ._Z1fPKcz 00aa5b28
