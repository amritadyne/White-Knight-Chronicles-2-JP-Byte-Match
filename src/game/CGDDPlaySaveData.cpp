#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_00412a54(int p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

void fn_00412aa4(int a0) {
    for (int i = 4; i < 12; ++i) { stub_00412a54(a0, i); }
}

}
