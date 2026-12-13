#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_0059af68(int p0, u16 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

void* fn_0059afd8(int a0) {
    int n = 0;
    for (int i = 0; i < 3; i++) n += stub_0059af68(a0, (u16)i);
    return (void*)n;
}

}
