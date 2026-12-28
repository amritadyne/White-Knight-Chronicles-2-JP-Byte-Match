#include "wkc2.h"
extern "C" { typedef void (*F)(); extern bool g_00010538_0; extern F* g_00010538_1; void fn_00bac380(void*) __attribute__((weak)); void fn_00bc2e80(void*); extern char g_00010538_3[]; }
extern "C" {
extern "C" void fn_00010538() { if (__builtin_expect(g_00010538_0, 0)) return; F f; while ((f = *g_00010538_1) != 0) { g_00010538_1++; f(); } if (fn_00bac380) fn_00bc2e80(g_00010538_3); g_00010538_0 = 1; }
}
