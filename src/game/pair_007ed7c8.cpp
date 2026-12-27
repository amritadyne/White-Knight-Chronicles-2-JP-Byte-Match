#include "wkc2.h"

extern "C" {

void* fn_001d192c(void*, void*, int);

struct unk_007ed7c8_a0_10e0;
struct unk_007ed7c8_a0_10e0 {
    char pad_0[1940];
    u32 f_794;
};
struct unk_007ed7c8_a0 {
    char pad_0[4320];
    unk_007ed7c8_a0_10e0* f_10e0;
};
extern char g_007ed7c8_0[];
extern char g_007ed7c8_1[];
void* fn_007ed7c8(unk_007ed7c8_a0* a0) {
    void* t0;
    void* t1;
    unk_007ed7c8_a0_10e0* v0;
    int v1;
    unk_007ed7c8_a0_10e0* v2;
    int v3;
    int v6;
    if ((int)(a0->f_10e0) != (int)(0)) {
        v0 = (unk_007ed7c8_a0_10e0*)(a0->f_10e0);
        t0 = fn_001d192c((void*)(v0), (void*)(g_007ed7c8_0), (int)(13));
        if ((int)(t0) != (int)(0)) {
            v1 = (int)((int)((u32)(FIELD(u16, t0, 10)) * 56) + (int)(v0->f_794));
        } else {
            v1 = (int)(0);
        }
        v2 = (unk_007ed7c8_a0_10e0*)(a0->f_10e0);
        t1 = fn_001d192c((void*)(v2), (void*)(g_007ed7c8_1), (int)(13));
        if ((int)(t1) != (int)(0)) {
            v3 = (int)((int)((u32)(FIELD(u16, t1, 10)) * 56) + (int)(v2->f_794));
        } else {
            v3 = (int)(0);
        }
        v6 = (int)((int)((u32)(FIELD(u32, v1, 52)) << 1) + (int)(FIELD(u32, v3, 52)));
    } else {
        v6 = (int)(0);
    }
    return (void*)(v6);
}

}
