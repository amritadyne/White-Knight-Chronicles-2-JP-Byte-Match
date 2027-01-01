#include "wkc2.h"
extern "C" { static __attribute__((noinline)) void stub_0051279c(void* s, float a, float b) { asm volatile("" : : "r"(s), "f"(a), "f"(b)); } }
struct S_00c2ca58 { char p[272]; float m_x; };
extern "C" void fn_00c2ca58(S_00c2ca58* self, float a) { self->m_x = a; stub_0051279c(self, 1.0f, a); }
extern "C" { static __attribute__((noinline)) void stub_005127a8(void* s, float a, float b) { asm volatile("" : : "r"(s), "f"(a), "f"(b)); } }
struct S_00c2ca70 { char p[276]; float m_x; };
extern "C" void fn_00c2ca70(S_00c2ca70* self, float a) { self->m_x = a; stub_005127a8(self, 1.0f, a); }
