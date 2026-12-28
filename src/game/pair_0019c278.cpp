#include "wkc2.h"
extern "C" { void fn_000866c8(void*); extern char g_01355200[]; } struct M { u32 a[4]; }; struct T { char* vt; M m; }; struct W { char p[596]; T o; }; static W g_014cb6e0; struct C { ~C() { __builtin_memset(g_014cb6e0.o.m.a, 0, 16); } }; extern "C" { void fn_0019c278() { g_014cb6e0.o.vt = g_01355200; C c; fn_000866c8(&g_014cb6e0.o); } }
