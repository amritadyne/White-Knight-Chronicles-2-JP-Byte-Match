// flags -O2
#include "wkc2.h"

extern "C" {

static bool __attribute__((noinline)) stub_006a8d98(void* p0) { bool r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_006a8e38(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
int fn_00bc31f0(void*, void*);

struct unk_006a8eac_a0 {
    char pad_0[16];
    u64 f_10;
    char pad_18[8];
    u8 f_20;
    char pad_21[63];
    u8 f_60;
    u8 f_61;
    char pad_62[18];
    u8 f_74;
};
struct unk_006a8eac_a1 {
    u64 f_0;
    u64 f_8;
};
int fn_006a8eac(unk_006a8eac_a0* a0, unk_006a8eac_a1* a1, void* a2) {
    int t2;
    stub_006a8e38((void*)(a0));
    a0->f_10 = (u64)(a1->f_0);
    ((u64*)(&a0->f_10))[1] = (u64)(a1->f_8);
    a0->f_74 = (u8)(1);
    fn_00bc31f0((void*)((&a0->f_20)), (void*)(a2));
    a0->f_60 = (u8)(1);
    t2 = stub_006a8d98((void*)(a0));
    if ((int)((u32)(t2) & 0xff) != (int)(0)) {
        a0->f_61 = (u8)(1);
        return (int)(1);
    }
    a0->f_74 = (u8)((u32)(t2) & 0xff);
    return (int)(0);
}

}
