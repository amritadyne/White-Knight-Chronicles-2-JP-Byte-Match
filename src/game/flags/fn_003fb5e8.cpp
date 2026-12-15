#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_003fb270(void* p0, void* p1, void* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

void fn_003fb5e8(void* a0, void* a1, int a2, int a3) {
    int v11;
    int v12;
    if ((int)(a1) != (int)(0)) {
        if ((int)(a3) != (int)(0)) {
            v11 = (int)(0);
            v12 = (int)(a2);
            do {
                stub_003fb270((void*)(a0), (void*)(a1), (void*)(v12));
                v11 = (int)(v11 + 1);
                v12 = (int)((char*)v12 + 20);
            } while ((int)(a3) != (int)(v11));
        }
    }
}

}
