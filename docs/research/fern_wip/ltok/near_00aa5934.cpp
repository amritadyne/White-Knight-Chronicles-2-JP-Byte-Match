// flags -O2
#include "wkc2.h"

extern "C" {

static u32 __attribute__((noinline)) stub_00aa56f0(int p0, void* p1, void* p2, void* p3) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

struct unk_00aa5934_a1 {
    u8 f_0;
};
extern char g_00aa5934_0[];
extern char g_00aa5934_1[];
int fn_00aa5934(int a0, unk_00aa5934_a1* a1, vector float q0, vector float q1, vector float q2, vector float q3, vector float q4, vector float q5, vector float q6, vector float q7, vector float q8, vector float q9, vector float q10, vector float q11) {
    void* t0;
    int v0;
    int v7;
    v7 = (int)(a0);
    for (;;) {
        t0 = (void*)stub_00aa56f0((int)(v7), (void*)(a1), (void*)(g_00aa5934_1), (void*)(g_00aa5934_0));
        if ((int)(FIELD(u8, t0, 0)) == (int)(0)) {
            v0 = (int)(FIELD(u8, t0, 0));
            v7 = (int)(t0);
            break;
        }
        v0 = (int)(a1->f_0);
        v7 = (int)(t0);
        if ((int)(v0) != (int)(0)) {
            break;
        }
    }
    return (int)(v7);
}

}
