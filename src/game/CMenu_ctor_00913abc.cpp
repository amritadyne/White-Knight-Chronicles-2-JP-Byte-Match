#include "wkc2.h"

extern "C" {

void wkc2_may_throw(void);
static void __attribute__((noinline)) stub_009133a0(void* p0) { wkc2_may_throw(); __asm__ volatile ("" : : "r"(p0)); }
int fn_00bc8af0(void*, void*, int);

typedef void* __attribute__((may_alias)) wkc2_vp_00913abc;
struct unk_00913abc_a0 {
    wkc2_vp_00913abc f_0;
    u8 f_4;
    char pad_5[30];
    u8 f_23;
    char pad_24[260];
    u8 f_128;
    char pad_129[3];
    u32 f_12c;
    u32 f_130;
    char pad_134[4];
    u32 f_138;
};
struct unk_00913abc_a0_t {
    wkc2_vp_00913abc f_0;
    u8 f_4;
    char pad_5[30];
    u8 f_23;
    char pad_24[260];
    u8 f_128;
    char pad_129[3];
    u32 f_12c;
    u32 f_130;
    char pad_134[4];
    u32 f_138;
};
static inline unk_00913abc_a0_t* unk_00913abc_a0_tp(unk_00913abc_a0* p) { return (unk_00913abc_a0_t*)p; }
extern char g_00913abc_0[];
extern char g_00913abc_1[];
extern char g_00913abc_2[];
struct cub_00913abc { __attribute__((always_inline)) cub_00913abc(unk_00913abc_a0* a0) { a0->f_0 = (void*)(g_00913abc_1); unk_00913abc_a0_tp(a0)->f_0 = (void*)(g_00913abc_2); fn_00bc8af0((void*)((&unk_00913abc_a0_tp(a0)->f_4)), (void*)(g_00913abc_0), (int)(32)); } __attribute__((always_inline)) ~cub_00913abc() { FIELD(void*, this, 0) = (void*)(g_00913abc_1); } };
struct cu_00913abc : cub_00913abc { static void* operator new(__SIZE_TYPE__, void* p) { return p; } __attribute__((always_inline)) cu_00913abc(unk_00913abc_a0* a0) : cub_00913abc(a0) { unk_00913abc_a0_tp(a0)->f_23 = (u8)(0); a0->f_128 = (u8)(0); unk_00913abc_a0_tp(a0)->f_130 = (u32)(-1); a0->f_138 = (u32)(0); unk_00913abc_a0_tp(a0)->f_12c = (u32)(130); stub_009133a0((void*)(this)); } };
void fn_00913abc(unk_00913abc_a0* a0) {
    new ((void*)(a0)) cu_00913abc(a0);
}

}
