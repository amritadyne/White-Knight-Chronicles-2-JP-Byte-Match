#include "wkc2.h"

extern "C" {

int fn_00038f84(void*);
int fn_00038fc0(void*, void*, int);
int fn_0003928c(void*, void*);
int fn_000394a4(void*, void*);
int fn_00039a08(void*);
int fn_0037a360(void*);
void* fn_0037a3c4(void*, int);
static void __attribute__((noinline)) stub_0045c860(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

struct unk_0045cb98_gma50;
struct unk_0045cb98_gma50 {
    void* f_0;
};
struct unk_0045cb98_a0 {
    void* f_0;
    char pad_4[12];
    u32 f_10;
};
extern unk_0045cb98_gma50 g_0045cb98_0;
extern char g_0045cb98_1[];
int fn_0045cb98(unk_0045cb98_a0* a0, void* a1, void* a2, u32 a3) {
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
            stub_0045c860((void*)(a0));
            a0->f_0 = (void*)(a1);
            (&g_0045cb98_0)->f_0 = (void*)(a0);
            fn_00038f84((void*)((&l)));
            fn_000394a4((void*)((&l)), (void*)(g_0045cb98_1));
            fn_00038fc0((void*)((&l)), (void*)(a2), (int)((int)a3));
            t5 = fn_0037a3c4((void*)(a1), (int)(1));
            fn_0003928c((void*)((&l)), (void*)(t5));
            fn_00039a08((void*)((&l)));
            a0->f_10 = (u32)((u32)(a0->f_10) | 0x80000000);
            return (int)(1);
        }
    }
    return (int)(0);
}

}
