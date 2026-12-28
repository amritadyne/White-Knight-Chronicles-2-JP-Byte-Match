#include "wkc2.h"
struct E { u32 a[5]; }; struct T { u32 z, y; E e[24]; }; extern "C" static bool __attribute__((noinline)) stub_003f9dc0(void* p0, E* p1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" E* fn_003f9dd0(void* s, T* t) { for (int i = 0; i < 24; i++) if ((u8)stub_003f9dc0(s, &t->e[i])) return (E*)&t->e[i]; return 0; }
}
