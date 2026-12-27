#include "wkc2.h"
extern "C" { void* fn_00bc31f0(char*, const char*); void fn_00078b9c(char*); void fn_00077d04(char*, const char*, int); extern char* g_0150a1a0;
struct N { char c[32]; void clear() { __builtin_memset(c, 0, 32); } void set(const char* s) { clear(); if (s) fn_00bc31f0(c, s); } void set2(const char* s) { clear(); fn_00bc31f0(c, s); } };
extern "C" void fn_0073f834(const char** p) { if (*p) { char b[32] = { 0 }; fn_00bc31f0(b, *p); fn_00078b9c(b); ((N*)(g_0150a1a0 + 304))->set2(b); } else ((N*)(g_0150a1a0 + 304))->clear(); } }
