#include "wkc2.h"
struct Q { char p[8]; void* m; }; extern "C" { void fn_00bc3a20(void*); int fn_00bc3cb0(void*, void*); int fn_00bc3a40(void*); }
extern "C" { static Q* __attribute__((noinline)) stub_00097fec(void* p0, void* p1) { Q* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" void fn_000987f8(void* a, void* b, void* c) { Q* q = stub_00097fec(a, b); if (q) { if (q->m) { fn_00bc3a20(q->m); fn_00bc3cb0(q, c); fn_00bc3a40(q->m); return; } fn_00bc3cb0(q, c); } }
