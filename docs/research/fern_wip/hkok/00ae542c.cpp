extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct T { virtual void v0(); u32 o[8]; u16 g[8]; T(); };
T::T() { for (u32 i = 0; i < 8; i++) { o[i] = 0; g[i] = 0; } }
// as ._ZN1TC1Ev 00ae542c
