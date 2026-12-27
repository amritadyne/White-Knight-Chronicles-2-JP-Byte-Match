// flags -O2
#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00a3ca28(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

struct unk_00a3ca70_a0 {
    char pad_0[8];
    u32 f_8;
    u32 f_c;
    char pad_10[16];
    u32 f_20;
};
extern char g_00a3ca70_0[];
void* fn_00a3ca70(unk_00a3ca70_a0* a0, void* a1) {
    int t0;
    void* t1;
    int v0;
    t0 = (int)stub_00a3ca28((void*)(a0));
    if ((int)(t0) != (int)(0)) {
        if ((int)(a0->f_c) == (int)(0)) {
            if ((int)(a0->f_20) != (int)(0)) {
                FIELD(u32, a1, 0) = (u32)(a0->f_20);
                return (void*)(0);
            }
            t1 = ((void* (*)(int, void*))(FIELD(void*, FIELD(u32, g_00a3ca70_0, 0), 72)))((int)((int)a0->f_8), (void*)((&a0->f_20)));
            if ((int)(t1) != (int)(0)) {
                return (void*)(t1);
            }
            FIELD(u32, a1, 0) = (u32)(a0->f_20);
            return (void*)(0);
        }
        v0 = (int)(50005);
    } else {
        v0 = (int)(2);
    }
    return (void*)(v0);
}

}
