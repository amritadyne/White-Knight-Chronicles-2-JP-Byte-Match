#include "wkc2.h"

extern "C" {

struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };
bv_ret_s12 fn_0002b48c(int);
void fn_0002b8ec(bv_ret_s12, void*, u32);
void* fn_0002b9a0(bv_ret_s12, u32, int);
static void __attribute__((noinline)) stub_006add7c(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static void __attribute__((noinline)) stub_006ae598(void* p0, void* p1, u32 p2, u32 p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); }
int fn_00bc2f00(u32);
int fn_00bc31f0(void*, void*);
int fn_00bc34b0(void*, u32);

struct unk_006bc4f8_l;
struct unk_006bc4f8_g424c;
struct unk_006bc4f8_g4250;
struct unk_006bc4f8_g4264;
struct unk_006bc4f8_g4268;
struct unk_006bc4f8_g426c;
struct unk_006bc4f8_g4270;
struct unk_006bc4f8_g4274;
struct unk_006bc4f8_g4278;
struct unk_006bc4f8_g427c;
struct unk_006bc4f8_g4280;
struct unk_006bc4f8_l {
    u64 f_0;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
};
struct unk_006bc4f8_g424c {
    u32 f_0;
};
struct unk_006bc4f8_g4250 {
    u32 f_0;
};
struct unk_006bc4f8_g4264 {
    u32 f_0;
};
struct unk_006bc4f8_g4268 {
    u32 f_0;
};
struct unk_006bc4f8_g426c {
    u32 f_0;
};
struct unk_006bc4f8_g4270 {
    u32 f_0;
};
struct unk_006bc4f8_g4274 {
    u32 f_0;
};
struct unk_006bc4f8_g4278 {
    u32 f_0;
};
struct unk_006bc4f8_g427c {
    u32 f_0;
};
struct unk_006bc4f8_g4280 {
    u32 f_0;
};
extern unk_006bc4f8_g424c g_006bc4f8_0;
extern unk_006bc4f8_g4250 g_006bc4f8_1;
extern unk_006bc4f8_g4264 g_006bc4f8_2;
extern unk_006bc4f8_g4268 g_006bc4f8_3;
extern unk_006bc4f8_g426c g_006bc4f8_4;
extern unk_006bc4f8_g4270 g_006bc4f8_5;
extern unk_006bc4f8_g4278 g_006bc4f8_6;
extern unk_006bc4f8_g4274 g_006bc4f8_7;
extern unk_006bc4f8_g427c g_006bc4f8_8;
extern unk_006bc4f8_g4280 g_006bc4f8_9;
void fn_006bc4f8(int a0, void* a1, void* a2, void* a3, void* a4, void* a5, void* a6, void* a7) {
    void* t1;
    int t13;
    int t14;
    int t15;
    t1 = fn_0002b9a0(fn_0002b48c((int)(17)), (u32)(36864), (int)(0));
    stub_006add7c((void*)(t1), (void*)(a1));
    stub_006ae598((void*)(a3), (void*)(t1), (u32)((&g_006bc4f8_0)->f_0), (u32)((&g_006bc4f8_1)->f_0));
    stub_006add7c((void*)(t1), (void*)(a1));
    stub_006ae598((void*)(a2), (void*)(t1), (u32)((&g_006bc4f8_2)->f_0), (u32)((&g_006bc4f8_3)->f_0));
    stub_006add7c((void*)(t1), (void*)(a1));
    stub_006ae598((void*)(a5), (void*)(t1), (u32)((&g_006bc4f8_4)->f_0), (u32)((&g_006bc4f8_5)->f_0));
    stub_006add7c((void*)(t1), (void*)(a1));
    stub_006ae598((void*)(a6), (void*)(t1), (u32)((&g_006bc4f8_7)->f_0), (u32)((&g_006bc4f8_6)->f_0));
    stub_006add7c((void*)(t1), (void*)(a1));
    stub_006ae598((void*)(a7), (void*)(t1), (u32)((&g_006bc4f8_8)->f_0), (u32)((&g_006bc4f8_9)->f_0));
    stub_006add7c((void*)(t1), (void*)(a1));
    t13 = fn_00bc34b0((void*)(t1), (u32)((&g_006bc4f8_9)->f_0));
    if ((int)(t13) != (int)(0)) {
        t14 = fn_00bc2f00((u32)((&g_006bc4f8_9)->f_0));
        t15 = fn_00bc31f0((void*)(a4), (void*)((int)(t13) + (int)(t14)));
    }
    fn_0002b8ec(fn_0002b48c((int)(17)), (void*)(t1), (u32)(36864));
}

}
