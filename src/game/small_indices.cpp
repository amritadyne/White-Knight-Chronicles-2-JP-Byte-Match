// Handles an index of 0 to 15.
#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00571988(int p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_00571bc8(int p0, u32 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_00571c48(int p0, u32 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

int fn_00571bf0(int a, int b) {
    u32 i = (signed char)stub_00571988(a, b);
    if (i > 15) return -1;
    return stub_00571bc8(a, i);
}

int fn_00571c70(int a, int b) {
    u32 i = (signed char)stub_00571988(a, b);
    if (i > 15) return -1;
    return stub_00571c48(a, i);
}

}
