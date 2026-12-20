#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00a4957c(u32 p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_00a495d0_a0 {
    char pad_0[8];
    u32 f_8;
};
int fn_00a495d0(unk_00a495d0_a0* a0, void* a1, void* a2, void* a3) {
    void* t0;
    t0 = stub_00a4957c((u32)(a0->f_8));
    ((void (*)(void*, void*, void*, void*))(FIELD(u32, t0, 148)))((void*)(a0), (void*)(a2), (void*)(a3), (void*)(a1));
    return (int)(0);
}

}
