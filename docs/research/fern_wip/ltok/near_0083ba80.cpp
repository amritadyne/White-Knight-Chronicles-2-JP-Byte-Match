// flags -O2
#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_0083af34(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_0083b3d0(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
int fn_00bc80a0(void*, int, int);
int fn_00bc8af0(void*, void*, int);

struct unk_0083ba80_a0 {
    void* f_0;
    u8 f_4;
    char pad_5[30];
    u8 f_23;
    char pad_24[104];
    u32 f_8c;
    char pad_90[60];
    void* f_cc;
    u8 f_d0;
    char pad_d1[483];
    u8 f_2b4;
    char pad_2b5[483];
    u32 f_498;
};
extern char g_0083ba80_0[];
extern char g_0083ba80_1[];
extern char g_0083ba80_2[];
void fn_0083ba80(unk_0083ba80_a0* a0) {
    a0->f_0 = (void*)(g_0083ba80_0);
    a0->f_0 = (void*)(g_0083ba80_2);
    fn_00bc8af0((void*)((&a0->f_4)), (void*)(g_0083ba80_1), (int)(32));
    a0->f_23 = (u8)(0);
    a0->f_498 = (u32)((u32)(a0->f_498) & 0x7fffffff);
    fn_00bc80a0((void*)((&a0->f_d0)), (int)(0), (int)(484));
    fn_00bc80a0((void*)((&a0->f_2b4)), (int)(0), (int)(484));
    a0->f_cc = (void*)((&a0->f_d0));
    a0->f_8c = (u32)(0);
    ((u32*)(&a0->f_8c))[15] = (u32)(0);
    ((u32*)(&a0->f_8c))[1] = (u32)(0);
    ((u32*)(&a0->f_8c))[2] = (u32)(0);
    ((u32*)(&a0->f_8c))[3] = (u32)(0);
    ((u32*)(&a0->f_8c))[4] = (u32)(0);
    ((u32*)(&a0->f_8c))[5] = (u32)(0);
    ((u32*)(&a0->f_8c))[6] = (u32)(0);
    ((u32*)(&a0->f_8c))[7] = (u32)(0);
    ((u32*)(&a0->f_8c))[8] = (u32)(0);
    ((u32*)(&a0->f_8c))[9] = (u32)(0);
    ((u32*)(&a0->f_8c))[10] = (u32)(0);
    ((u32*)(&a0->f_8c))[11] = (u32)(0);
    ((u32*)(&a0->f_8c))[12] = (u32)(0);
    ((u32*)(&a0->f_8c))[13] = (u32)(0);
    ((u32*)(&a0->f_8c))[14] = (u32)(0);
    stub_0083af34((void*)(a0));
    stub_0083b3d0((void*)(a0));
}

}
