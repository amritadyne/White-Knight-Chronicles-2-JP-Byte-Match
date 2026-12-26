#include "wkc2.h"

extern "C" {

struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };
bv_ret_s12 fn_0002b48c(int);
void fn_0002b8ec(bv_ret_s12, void*, int);
void* fn_0002b9a0(bv_ret_s12, int, int);
static void __attribute__((noinline)) stub_006add7c(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static void __attribute__((noinline)) stub_006ae598(void* p0, void* p1, u32 p2, u32 p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); }

struct unk_006bc3ec_l;
struct unk_006bc3ec_g424c;
struct unk_006bc3ec_g4250;
struct unk_006bc3ec_g4264;
struct unk_006bc3ec_g4268;
struct unk_006bc3ec_l {
    u64 f_0;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
};
struct unk_006bc3ec_g424c {
    u32 f_0;
};
struct unk_006bc3ec_g4250 {
    u32 f_0;
};
struct unk_006bc3ec_g4264 {
    u32 f_0;
};
struct unk_006bc3ec_g4268 {
    u32 f_0;
};
extern unk_006bc3ec_g424c g_006bc3ec_0;
extern unk_006bc3ec_g4250 g_006bc3ec_1;
extern unk_006bc3ec_g4268 g_006bc3ec_2;
extern unk_006bc3ec_g4264 g_006bc3ec_3;
void fn_006bc3ec(int a0, void* a1, void* a2, void* a3) {
    void* t1;
    t1 = fn_0002b9a0(fn_0002b48c((int)(17)), (int)(262144), (int)(0));
    stub_006add7c((void*)(t1), (void*)(a1));
    stub_006ae598((void*)(a3), (void*)(t1), (u32)((&g_006bc3ec_0)->f_0), (u32)((&g_006bc3ec_1)->f_0));
    stub_006add7c((void*)(t1), (void*)(a1));
    stub_006ae598((void*)(a2), (void*)(t1), (u32)((&g_006bc3ec_3)->f_0), (u32)((&g_006bc3ec_2)->f_0));
    fn_0002b8ec(fn_0002b48c((int)(17)), (void*)(t1), (int)(262144));
}

}
