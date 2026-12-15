#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00a93b0c(int p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_00a958b4_a1 {
    u32 f_0;
};
extern char g_00a958b4_0[];
void* fn_00a958b4(int a0, unk_00a958b4_a1* a1) {
    void* t0;
    int v3;
    t0 = stub_00a93b0c((int)(a0), (void*)(g_00a958b4_0));
    if ((int)(t0) != (int)(0)) {
        if ((int)(a1) != (int)(0)) {
            a1->f_0 = (u32)((u32)(__builtin_abs((int)((u32)(FIELD(u32, t0, 140)) ^ 0x2)) + -1) >> 31);
        }
        v3 = (int)(FIELD(u32, t0, 148));
    } else {
        v3 = (int)(0);
    }
    return (void*)(v3);
}

}
