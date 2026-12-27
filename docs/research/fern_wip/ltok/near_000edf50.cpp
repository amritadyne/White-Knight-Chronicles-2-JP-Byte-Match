// flags -O2
#include "wkc2.h"

extern "C" {

int fn_000e95d4(void*);
bool fn_000ea390(int, u32, int);
static int __attribute__((noinline)) stub_000edd6c(void* p0, int p1, int p2, int p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }

struct unk_000edf50_a0 {
    char pad_0[56];
    u32 f_38;
    u32 f_3c;
    char pad_40[16];
    u32 f_50;
    u8 f_54;
};
int fn_000edf50(unk_000edf50_a0* a0) {
    int t0;
    int t1;
    int t2;
    a0->f_50 = (u32)(5);
    t0 = fn_000e95d4((void*)(a0));
    if ((int)(t0) < (int)(0)) {
        return (int)(-2);
    }
    t1 = stub_000edd6c((void*)((&a0->f_54)), (int)(1280), (int)(720), (int)(5));
    if ((int)(t1) < (int)(0)) {
        return (int)(-2);
    }
    a0->f_3c = (u32)(1386240);
    a0->f_50 = (u32)(5);
    t2 = fn_000ea390((int)(128), (u32)(1386240), (int)(4));
    a0->f_38 = (u32)(t2);
    return (int)((((u32)(-__builtin_abs((int)(t2))) >> 30) & 0x2) + -2);
}

}
