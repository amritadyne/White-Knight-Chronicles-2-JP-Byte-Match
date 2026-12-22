#include "wkc2.h"
static __attribute__((noinline)) void fn_0051279c(void* s, float a, float b) { asm volatile("" : : "r"(s), "f"(a), "f"(b)); }
struct S_00c2ca58 { char p[272]; float m_x; };
extern "C" void fn_00c2ca58(S_00c2ca58* self, float a) { self->m_x = a; fn_0051279c(self, 1.0f, a); }
struct S_00c2ca70 { char p[276]; float m_x; };
extern "C" void fn_00c2ca70(S_00c2ca70* self, float a) { self->m_x = a; fn_0051279c(self, 1.0f, a); }
