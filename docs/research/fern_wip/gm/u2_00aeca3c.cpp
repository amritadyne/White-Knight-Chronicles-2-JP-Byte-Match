#include "wkc2.h"
static u64 __attribute__((noinline)) stub_00b6a848() { u64 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" u64 fn_00b6a848();
struct Rn { char z[80]; u64 m_80; };
float f(Rn* p) { return (float)p->m_80 / (float)stub_00b6a848(); }
// as ._Z1fP2Rn 00aeca3c
