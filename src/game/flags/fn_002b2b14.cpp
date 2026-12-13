#include "wkc2.h"

extern "C" {

int fn_000769b4(void*, u32, int, int, int, int);
static int __attribute__((noinline)) stub_002b2120(void* p0, void* p1, void* p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern char g_002b2b14_0[];
int fn_002b2b14(void* a0, int a1, void* a2) {
    int t0;
    int t1;
    char l[8] __attribute__((aligned(8)));
    int v11;
    int v12;
    int v17;
    if ((u32)(a2) <= (u32)(3)) {
        if ((int)(a2) != (int)(0)) {
            v11 = (int)(0);
            v12 = (int)(0);
            do {
                t0 = fn_000769b4((void*)(g_002b2b14_0), (u32)(FIELD(u32, (int)(v12) + (int)(a1), 0)), (int)(0), (int)(-1), (int)(0), (int)(0));
                FIELD(u32, (char*)(&l) + (int)(v12), 0) = (u32)(t0);
                v11 = (int)(v11 + 1);
                v12 = (int)(v12 + 4);
            } while ((int)(a2) != (int)(v11));
        }
        t1 = stub_002b2120((void*)(a0), (void*)((&l)), (void*)(a2));
        v17 = (int)(t1);
    } else {
        v17 = (int)(-1);
    }
    return (int)(v17);
}

}
