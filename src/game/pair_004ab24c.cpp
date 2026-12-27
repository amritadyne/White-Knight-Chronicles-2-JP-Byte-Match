#include "wkc2.h"
struct T { u32 a[65]; }; extern const T g_004ab24c_0;
extern "C" u32 fn_004ab24c(void*, u32 i) { T t = g_004ab24c_0; if ((u32)i > 63) return 0; return t.a[i]; }
