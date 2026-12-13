#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_0005bd60(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static void __attribute__((noinline)) stub_0005dd00(void* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

void fn_0005dd00(void* a0, void* a1) {
    void* v11;
    if (a1 != 0) {
        v11 = (void*)(a1);
        do {
            stub_0005bd60((void*)(a0), (void*)(v11));
            stub_0005dd00((void*)(a0), (u32)(FIELD(u32, v11, 60)));
            v11 = (void*)(FIELD(u32, v11, 68));
        } while ((int)(v11) != (int)(0));
    }
}

}
