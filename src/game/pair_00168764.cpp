#include "wkc2.h"
struct P { char p[52]; int a; void* b; }; extern "C" void* fn_0015c288(void*); extern "C" void* fn_001fe38c(void*); extern "C" void fn_0020d8d0(void*, void*); extern "C" { static P** __attribute__((noinline)) stub_0016820c(void* p0) { P** r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } 
extern "C" void fn_00168764(void* s) { P** q = stub_0016820c(s); if (q) { P* p = *q; if (p) { if (p->a) { void* r = fn_0015c288(p); if (r) { void* t = fn_001fe38c(r); if (p->b) fn_0020d8d0(p->b, t); } } } } }
