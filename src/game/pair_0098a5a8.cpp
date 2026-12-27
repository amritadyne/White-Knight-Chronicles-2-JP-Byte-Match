#include "wkc2.h"
struct A { char p[1128]; int x; }; struct G { char p[16]; A* a; int z; void* b; int y[5]; void* c; };
extern G* g_014fae3c; extern "C" void fn_00964100(void*); extern "C" void fn_009ac820(void*); extern "C" void fn_0099297c(void*); extern "C" { static void __attribute__((noinline)) stub_0098a4c8() { __asm__ volatile ("" : : ); } } 
extern "C" int fn_0098a5a8() { stub_0098a4c8(); if (g_014fae3c->a) fn_00964100(&g_014fae3c->a->x); if (g_014fae3c->b) fn_009ac820(g_014fae3c->b); if (g_014fae3c->c) fn_0099297c(g_014fae3c->c); return 1; }
