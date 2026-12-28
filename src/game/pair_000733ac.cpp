#include "wkc2.h"
extern "C" { int fn_00bc3900(const char*, const char*) __attribute__((pure)); extern const char g_000733ac_1[]; } inline bool eq(const char* a, const char* b) { return fn_00bc3900(a, b) == 0; }
extern "C" {
extern "C" int fn_000733ac(const char* s) { return eq(s, "true") || eq(s, "on") || eq(s, "yes"); }
}
