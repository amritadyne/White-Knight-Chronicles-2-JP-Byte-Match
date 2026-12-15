#include "wkc2.h"

extern "C" {

int fn_00038f84(void*);
int fn_00038fc0(void*, void*, int);
int fn_0003928c(void*, void*);
int fn_000394a4(void*, void*);
int fn_00039a08(void*);
int fn_0037a360(void*);
void* fn_0037a3c4(void*, int);
static void __attribute__((noinline)) stub_004a957c(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

struct unk_004a9d44_gm584;
struct unk_004a9d44_gm584 {
    void* f_0;
};
struct unk_004a9d44_a0 {
    void* f_0;
    char pad_4[48];
    u32 f_34;
};
extern unk_004a9d44_gm584 g_004a9d44_0;
extern char g_004a9d44_1[];
int fn_004a9d44(unk_004a9d44_a0* a0, void* a1, void* a2, u32 a3) {
    int t0;
    void* t5;
    char l[2096] __attribute__((aligned(8)));
    if ((int)(a1) != (int)(0)) {
        if ((int)(a2) != (int)(0)) {
            if ((int)(a3) == (int)(0)) {
                return (int)(0);
            }
            t0 = fn_0037a360((void*)(a1));
            if ((int)((u32)(t0) & 0xff) == (int)(0)) {
                return (int)(0);
            }
            stub_004a957c((void*)(a0));
            a0->f_0 = (void*)(a1);
            (&g_004a9d44_0)->f_0 = (void*)(a0);
            fn_00038f84((void*)((&l)));
            fn_000394a4((void*)((&l)), (void*)(g_004a9d44_1));
            fn_00038fc0((void*)((&l)), (void*)(a2), (int)((int)a3));
            t5 = fn_0037a3c4((void*)(a1), (int)(1));
            fn_0003928c((void*)((&l)), (void*)(t5));
            fn_00039a08((void*)((&l)));
            a0->f_34 = (u32)((u32)(a0->f_34) | 0x80000000);
            return (int)(1);
        }
    }
    return (int)(0);
}

}
