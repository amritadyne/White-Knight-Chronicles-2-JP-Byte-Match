#include "wkc2.h"
extern "C" { int fn_01057a28(u16); void fn_01057a08(u16); } static const u16 g_000e205c_0[] = {14, 18, 37, 36, 6, 38, 39, 40, 41, 42, 8, 0xffff};
extern "C" {
extern "C" void fn_000e205c() { for (const u16* p = g_000e205c_0; *p != 0xffff; p++) if (fn_01057a28(*p) != 0) fn_01057a08(*p); }
}
