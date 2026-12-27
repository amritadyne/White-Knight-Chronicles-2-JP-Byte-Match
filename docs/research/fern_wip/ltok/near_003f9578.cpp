// flags -O2
#include "wkc2.h"

extern "C" {

bool fn_000769b4(void*, void*, int, int, int, int);

struct unk_003f9578_a0 {
    char pad_0[8];
    u32 f_8;
};
extern char g_003f9578_0[];
void* fn_003f9578(unk_003f9578_a0* a0, void* a1) {
    int t0;
    int v0;
    if ((int)(a1) == (int)(0)) {
        return (void*)(0);
    }
    if ((int)(a0->f_8) == (int)(0)) {
        return (void*)(0);
    }
    t0 = fn_000769b4((void*)(g_003f9578_0), (void*)(a1), (int)(0), (int)(-1), (int)(0), (int)(0));
    for (v0 = 0; v0 < 16; v0++) {
        if ((int)(FIELD(u32, (int)(a0->f_8) + (int)(((int)((u32)((int)(v0) * 1) << 7) - (int)((u32)((int)(v0) * 1) << 3)) + 208), 24)) == (int)(t0)) {
            if ((int)(FIELD(u32, (int)(a0->f_8) + (int)(((int)((u32)((int)(v0) * 1) << 7) - (int)((u32)((int)(v0) * 1) << 3)) + 208), 0)) < (int)(0)) {
                return (void*)((int)(a0->f_8) + (int)(((int)((u32)((int)(v0) * 1) << 7) - (int)((u32)((int)(v0) * 1) << 3)) + 208));
            }
        }
    }
    return (void*)(0);
}

}
