#include "wkc2.h"


extern "C" {

int fn_00038f84(void*);
int fn_00038fc0(void*, void*, int);
int fn_0003928c(void*, void*);
int fn_000394a4(void*, void*);
int fn_00039a08(void*);
int fn_0037a360(void*);
void* fn_0037a3c4(void*, int);
static int __attribute__((noinline)) stub_00470dd4(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_00481c98_a0 {
    void* f_0;
    void* f_4;
    char pad_5[84];
    void* f_18;
};
struct fg_g_00481c98_0 {
    u32 f_0;
};
extern fg_g_00481c98_0 g_00481c98_0;
extern char g_00481c98_1[];
int fn_00481c98(unk_00481c98_a0* a0, void* a1, void* a2, u32 a3) {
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
            stub_00470dd4((void*)(a0));
            
a0->f_4 = 0;
g_00481c98_0.f_0 = (u32)(a0);
a0->f_18 = (void*)(a1);
            fn_00038f84((void*)((&l)));
            fn_000394a4((void*)((&l)), (void*)(g_00481c98_1));
            fn_00038fc0((void*)((&l)), (void*)(a2), (int)((int)a3));
            t5 = fn_0037a3c4((void*)(a1), (int)(1));
            fn_0003928c((void*)((&l)), (void*)(t5));
            fn_00039a08((void*)((&l)));
            g_00481c98_0.f_0 = (u32)(0); return (int)(1);
        }
    }
    return (int)(0);
}

}
