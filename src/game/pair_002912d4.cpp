#include "wkc2.h"
struct E { char m[488];  }; static void __attribute__((noinline)) stub_00290f54(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
struct S { E e[40]; E* at(int i) { return &e[i]; } };
extern "C" void fn_002912d4(S* e) { for (u64 i = 0; i < 40; i++) stub_00290f54(e->at(i)); }
