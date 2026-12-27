// flags -O2
#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00a3ca28(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a3d0cc(int p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

struct unk_00a3d134_a0 {
    char pad_0[8];
    u32 f_8;
    u32 f_c;
};
extern char g_00a3d134_0[];
void* fn_00a3d134(unk_00a3d134_a0* a0, void* a1, void* a2, void* a3) {
    int t0;
    void* t1;
    FIELD(u32, a1, 0) = (u32)(0);
    t0 = (int)stub_00a3ca28((void*)(a0));
    if ((int)(t0) != (int)(0)) {
        if ((int)(a0->f_c) != (int)(3)) {
            return (void*)(50005);
        }
        t1 = ((void* (*)(int, void*, void*, void*))(FIELD(void*, FIELD(u32, g_00a3d134_0, 0), 44)))((int)((int)a0->f_8), (void*)(a1), (void*)(a2), (void*)(a3));
        if ((int)(t1) != (int)(0)) {
            return (void*)(t1);
        }
        if ((int)(FIELD(u32, a1, 0)) == (int)(0)) {
            return (void*)(t1);
        }
        stub_00a3d0cc((int)(0), (int)(28), (int)(0));
        return (void*)(t1);
    }
    return (void*)(2);
}

}
