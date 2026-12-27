// flags -O2
#include "wkc2.h"

extern "C" {

bool fn_0003f9e4(void*);
void* fn_0003faac(void*);
int fn_000769b4(void*, void*, int, int, int, int);
int fn_002b2120_2(u32, void*, int, int, int, int);
int fn_002b2120(u32, void*, int);

struct unk_00356d64_l;
struct unk_00356d64_gm1b80_1;
struct unk_00356d64_gm1b80_2;
struct unk_00356d64_gm1b80;
struct unk_00356d64_gm1b80_1_0;
struct unk_00356d64_gm1b80_2_0;
struct unk_00356d64_gm1b80_0;
struct unk_00356d64_l {
    u32 f_0;
};
struct unk_00356d64_gm1b80_1 {
    unk_00356d64_gm1b80_1_0* f_0;
};
struct unk_00356d64_gm1b80_2 {
    unk_00356d64_gm1b80_2_0* f_0;
};
struct unk_00356d64_gm1b80 {
    unk_00356d64_gm1b80_0* f_0;
};
struct unk_00356d64_gm1b80_1_0 {
    char pad_0[8];
    u32 f_8;
};
struct unk_00356d64_gm1b80_2_0 {
    char pad_0[8];
    u32 f_8;
};
struct unk_00356d64_gm1b80_0 {
    char pad_0[8];
    u32 f_8;
};
struct unk_00356d64_a0 {
    u32 f_0;
};
extern unk_00356d64_gm1b80 g_00356d64_0;
extern char g_00356d64_1[];
int fn_00356d64(unk_00356d64_a0* a0) {
    int t1;
    void* t3;
    int t5;
    unk_00356d64_l l;
    l.f_0 = (u32)(0);
    if ((int)(a0->f_0) != (int)(2)) {
        if ((int)(a0->f_0) != (int)(0)) {
            fn_002b2120((u32)((&g_00356d64_0)->f_0->f_8), (void*)((&l)), (int)(1));
            return (int)(1);
        }
        t1 = fn_0003f9e4((void*)(a0));
        l.f_0 = (u32)(t1);
        fn_002b2120((u32)((&g_00356d64_0)->f_0->f_8), (void*)((&l)), (int)(1));
        return (int)(1);
    }
    t3 = fn_0003faac((void*)(a0));
    if ((int)(t3) == (int)(0)) {
        fn_002b2120_2((u32)((&g_00356d64_0)->f_0->f_8), (void*)((&l)), (int)(1), (int)(-1), (int)(0), (int)(0));
        return (int)(1);
    }
    t5 = fn_000769b4((void*)(g_00356d64_1), (void*)(t3), (int)(0), (int)(-1), (int)(0), (int)(0));
    l.f_0 = (u32)(t5);
    fn_002b2120((u32)((&g_00356d64_0)->f_0->f_8), (void*)((&l)), (int)(1));
    return (int)(1);
}

}
