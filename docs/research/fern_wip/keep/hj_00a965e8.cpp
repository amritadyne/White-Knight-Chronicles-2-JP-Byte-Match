#include "wkc2.h"
typedef __builtin_va_list va_list_; extern "C" { void fn_01056944(char*, const char*, va_list_); int fn_00a95f74(const char*); }
int f(const char* s, ...) { char b[256]; va_list_ v; __builtin_va_start(v, s); fn_01056944(b, s, v); return fn_00a95f74(b); }
// as ._Z1fPKcz 00a965e8
