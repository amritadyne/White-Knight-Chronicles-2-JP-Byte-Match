#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_002ccfbc(void* p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_002cd080_a0 {
    char pad_0[124];
    u32 f_7c;
};
void fn_002cd080(unk_002cd080_a0* a0) {
    void* t0;
    u32 v0;
    int v12;
    if ((int)(a0->f_7c) != (int)(0)) {
        v0 = (u32)(a0->f_7c);
        v12 = (int)(0);
        do {
            t0 = stub_002ccfbc((void*)((&a0->f_7c)), (void*)(v12));
            FIELD(vec, t0, 0) = (vector float){0, 0, 0, 0};
            v12 = (int)((char*)v12 + 1);
        } while ((int)(v0) != (int)(v12));
    }
}

}
