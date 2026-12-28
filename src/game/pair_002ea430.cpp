#include "wkc2.h"
struct Q { char p[16]; ~Q(); Q() {} } __attribute__((aligned(16))); extern "C" { void fn_00552830(Q*, void*); bool fn_0055b318(Q*); bool fn_00557194(Q*); void fn_00556554(Q*); } inline Q::~Q() { fn_00556554(this); } extern "C" static void* __attribute__((noinline)) stub_002e9830(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_002ea430(void* s) { void* t = stub_002e9830(s); if (({ bool c_ = !t; c_; })) return 1; bool r = 1; Q q; fn_00552830(&q, t); if (fn_0055b318(&q)) r = !fn_00557194(&q); return r; }
}
