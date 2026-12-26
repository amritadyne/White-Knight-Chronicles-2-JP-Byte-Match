#include "wkc2.h"

extern "C" {

void wkc2_may_throw(void);
static void __attribute__((noinline)) stub_006fa1b8(void* p0) { wkc2_may_throw(); __asm__ volatile ("" : : "r"(p0)); }
int fn_00bc2f10(void*, void*, int);

typedef void* __attribute__((may_alias)) wkc2_vp_006fa2e0;
struct unk_006fa2e0_a0 {
    wkc2_vp_006fa2e0 f_0;
    u8 f_4;
    char pad_5[30];
    u8 f_23;
    char pad_24[466];
    u8 f_1f6;
    char pad_1f7[5];
    u8 f_1fc;
    char pad_1fd[3];
    u32 f_200;
};
struct unk_006fa2e0_a0_t {
    wkc2_vp_006fa2e0 f_0;
    u8 f_4;
    char pad_5[30];
    u8 f_23;
    char pad_24[466];
    u8 f_1f6;
    char pad_1f7[5];
    u8 f_1fc;
    char pad_1fd[3];
    u32 f_200;
};
static inline unk_006fa2e0_a0_t* unk_006fa2e0_a0_tp(unk_006fa2e0_a0* p) { return (unk_006fa2e0_a0_t*)p; }
extern char g_006fa2e0_0[];
extern char g_006fa2e0_1[];
extern char g_006fa2e0_2[];
struct cub_006fa2e0 { __attribute__((always_inline)) cub_006fa2e0(unk_006fa2e0_a0* a0) { a0->f_0 = (void*)(g_006fa2e0_1); unk_006fa2e0_a0_tp(a0)->f_0 = (void*)(g_006fa2e0_2); fn_00bc2f10((void*)((&unk_006fa2e0_a0_tp(a0)->f_4)), (void*)(g_006fa2e0_0), (int)(32)); } __attribute__((always_inline)) ~cub_006fa2e0() { FIELD(void*, this, 0) = (void*)(g_006fa2e0_1); } };
struct cu_006fa2e0 : cub_006fa2e0 { static void* operator new(__SIZE_TYPE__, void* p) { return p; } __attribute__((always_inline)) cu_006fa2e0(unk_006fa2e0_a0* a0) : cub_006fa2e0(a0) { unk_006fa2e0_a0_tp(a0)->f_23 = (u8)(0); a0->f_1fc = (u8)(0); unk_006fa2e0_a0_tp(a0)->f_1f6 = (u8)(0); stub_006fa1b8((void*)(this)); a0->f_200 = (u32)(2); } };
void fn_006fa2e0(unk_006fa2e0_a0* a0) {
    new ((void*)(a0)) cu_006fa2e0(a0);
}

}
