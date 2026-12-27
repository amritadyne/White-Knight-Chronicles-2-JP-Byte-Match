#include "wkc2.h"
extern "C" { extern u32 g_any; struct E { char p[5748]; int k; char q[16]; int id; char r[6]; u8 on; }; void __attribute__((noinline)) stub_0001d55c(void* a, int b, u32 c) { g_any++; }
extern "C" void fn_0001d5f0(char* a, int id, u32 v) { for (int i = 0; i < 14336; i += 112) { E* e = (E*)(a + i); if (e->on && e->id == id) stub_0001d55c(a, e->k, v); } } }
