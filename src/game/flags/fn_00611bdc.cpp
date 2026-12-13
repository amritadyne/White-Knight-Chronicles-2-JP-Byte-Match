#include "wkc2.h"

extern "C" {

int fn_005edb28(u32, void*);
void fn_005f2330(u32, u32, int);
void fn_005f49e8(u32, int, int, int);
static void __attribute__((noinline)) stub_00610470(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

struct unk_00611bdc_a0 {
    char pad_0[36];
    u32 f_24;
    char pad_28[140];
    u8 f_b4;
    char pad_b5[75];
    u32 f_100;
};
struct unk_00611bdc_a3 {
    char pad_0[4];
    u32 f_4;
};
int fn_00611bdc(unk_00611bdc_a0* a0, int a1, void* a2, unk_00611bdc_a3* a3) {
    int t0;
    if ((int)(((u32)(a0->f_100) >> 29) & 0x1) == (int)(0)) {
        t0 = fn_005edb28((u32)(a0->f_24), (void*)((&a0->f_b4)));
    }
    fn_005f49e8((u32)(a0->f_24), (int)(43), (int)(0), (int)(0));
    fn_005f2330((u32)(a0->f_24), (u32)(a3->f_4), (int)(3));
    stub_00610470((void*)(a0), (void*)(a2));
    return (int)(1);
}

}
