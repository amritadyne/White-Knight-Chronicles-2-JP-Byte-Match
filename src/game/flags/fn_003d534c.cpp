#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_003d5314(void* p0, int p1, int p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

int fn_003d534c(void* a0, int a1, int a2, u32 a3) {
    int v11;
    if ((int)(a2) > (int)(a1)) {
        v11 = (int)(a1);
        do {
            stub_003d5314((void*)(a0), (int)(v11), (int)((int)a3));
            v11 = (int)(v11 + 1);
        } while ((int)(a2) > (int)(v11));
    }
    return (int)(1);
}

}
