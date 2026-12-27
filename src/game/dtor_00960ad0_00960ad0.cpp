#include "wkc2.h"
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_00960810(void* p) { stub_any(); }
struct E { u32 a; u32 b : 4, c : 28; ~E() { b = 0; a = 0; } };
struct D_00960ad0 { char q[16]; E e[31]; ~D_00960ad0(); };
D_00960ad0::~D_00960ad0() { stub_00960810(this); }
