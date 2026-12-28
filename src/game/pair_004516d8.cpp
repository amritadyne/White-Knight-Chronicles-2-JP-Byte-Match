#include "wkc2.h"
struct T3 { u32 t[33]; }; extern "C" extern const T3 g_004516d8_0;
extern "C" {
extern "C" u32 fn_004516d8(void*, u32* d, u32 n) { T3 t = g_004516d8_0; u32 i = 0; u32* p = t.t; while (i < n && *p) { i++; *d++ = *p++; } return i; }
}
