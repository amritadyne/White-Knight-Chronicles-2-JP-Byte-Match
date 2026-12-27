// flags -O2
#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00a31fb8(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a3224c(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_00a3232c_a0 {
    char pad_0[132];
    u32 f_84;
};
extern char g_00a3232c_0[];
int fn_00a3232c(unk_00a3232c_a0* a0) {
    int t0;
    int t1;
    int t2;
    int t3;
    if ((int)(a0->f_84) != (int)(0)) {
        if ((u32)(FIELD(u32, g_00a3232c_0, 0)) > (u32)(2)) {
            t0 = stub_00a3224c((void*)(a0));
            return (int)(t0);
        }
        FIELD(void*, g_00a3232c_0, 0) = (void*)(FIELD(u32, g_00a3232c_0, 0) + 1);
        t1 = (int)stub_00a31fb8((void*)(FIELD(void*, g_00a3232c_0, 0)));
        if ((int)(t1) != (int)(0)) {
            t2 = stub_00a3224c((void*)(a0));
            return (int)(t2);
        }
        return (int)(t1);
    }
    t3 = stub_00a3224c((void*)(a0));
    return (int)(t3);
}

}
