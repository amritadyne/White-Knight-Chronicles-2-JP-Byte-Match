// flags -O2
#include "wkc2.h"

extern "C" {

int fn_000769b4(void*, void*, int, int, int, int);
static int __attribute__((noinline)) stub_004129fc(int p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int fn_00bc2f10(void*, void*, int);

extern char g_0041afc8_0[];
int fn_0041afc8(int a0, int a1, void* a2) {
    void* t0;
    int t2;
    int v0;
    t0 = (void*)stub_004129fc((int)(a0), (int)(a1));
    if ((int)(t0) != (int)(0)) {
        fn_00bc2f10((void*)((char*)t0 + 8), (void*)(a2), (int)(31));
        FIELD(u8, t0, 39) = (u8)(0);
        t2 = fn_000769b4((void*)(g_0041afc8_0), (void*)(a2), (int)(0), (int)(-1), (int)(0), (int)(0));
        FIELD(u32, t0, 40) = (u32)(t2);
        v0 = (int)(t2);
    } else {
        v0 = (int)((char*)t0 + 8);
    }
    return (int)(v0);
}

}
