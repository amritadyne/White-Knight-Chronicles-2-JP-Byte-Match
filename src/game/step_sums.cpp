// Adds up the results of thirty steps.
#include "wkc2.h"

struct step_info {
    u32 f_0;
    u32 f_4;
    u32 f_8;
};

extern "C" {

static step_info __attribute__((noinline)) stub_0002b48c(int i) { step_info r; __asm__ volatile ("" : "=m"(r) : "r"(i)); return r; }
static int __attribute__((noinline)) stub_0002b4d0(step_info x, int y) { int r; __asm__ volatile ("" : "=r"(r) : "m"(x), "r"(y)); return r; }
static int __attribute__((noinline)) stub_0002b538(step_info x, int y) { int r; __asm__ volatile ("" : "=r"(r) : "m"(x), "r"(y)); return r; }

u32 fn_0002b580(int a) {
    u32 n = 0;
    for (int i = 0; i < 30; i++) n += stub_0002b4d0(stub_0002b48c(i), a);
    return n;
}

u32 fn_0002b604(int a) {
    u32 n = 0;
    for (int i = 0; i < 30; i++) n += stub_0002b538(stub_0002b48c(i), a);
    return n;
}

}
