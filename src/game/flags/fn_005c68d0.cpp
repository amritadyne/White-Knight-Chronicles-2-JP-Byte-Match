#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_005c665c(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_005c6758(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_005c67f4(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_005c68d0_a1 {
    char pad_0[4];
    u16 f_4;
};
int fn_005c68d0(void* a0, unk_005c68d0_a1* a1) {
    int t0;
    int t1;
    int t2;
    if ((int)(a1->f_4) != (int)(10)) {
        if ((int)(a1->f_4) != (int)(15)) {
            if ((int)(a1->f_4) != (int)(2)) {
                return (int)(1);
            }
            t0 = stub_005c665c((void*)(a0), (void*)(a1));
            return (int)((int)((u32)(t0) & 0xff));
        }
        t1 = stub_005c6758((void*)(a0), (void*)(a1));
        return (int)((int)((u32)(t1) & 0xff));
    }
    t2 = stub_005c67f4((void*)(a0), (void*)(a1));
    return (int)((int)((u32)(t2) & 0xff));
}

}
