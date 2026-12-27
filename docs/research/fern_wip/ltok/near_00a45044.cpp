// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00a3fc2c(void*);
int fn_00a40024(void*, u32);
static int __attribute__((noinline)) stub_00a44f68(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
int fn_00bc8580(u32, u32, u32);

struct unk_00a45044_l;
struct unk_00a45044_l {
    u32 f_0;
};
struct unk_00a45044_a1 {
    char pad_0[4];
    u32 f_4;
    u32 f_8;
};
u32 fn_00a45044(void* a0, unk_00a45044_a1* a1) {
    int t0;
    int t3;
    unk_00a45044_l l;
    u32 v0;
    int v1;
    if ((int)(a1) != (int)(0)) {
        t0 = fn_00a40024((void*)((&l)), (u32)((u32)(a1->f_4) << 2));
        if ((int)(t0) == (int)(0)) {
            v0 = (u32)((u32)(a1->f_4) << 2);
            fn_00bc8580((u32)(l.f_0), (u32)(a1->f_8), (u32)(v0));
            fn_00a3fc2c((void*)((&a1->f_8)));
            t3 = stub_00a44f68((void*)(a0), (void*)(a1));
            if ((int)(t3) != (int)(0)) {
                return (u32)((u32)(100) & (u32)(102));
            }
            fn_00bc8580((u32)(a1->f_8), (u32)(l.f_0), (u32)(v0));
            fn_00a3fc2c((void*)((&l)));
            return (u32)((u32)(0) & (u32)(102));
        }
        v1 = (int)(100);
    } else {
        v1 = (int)(2);
    }
    return (u32)((u32)(v1) & (u32)(102));
}

}
