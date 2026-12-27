// flags -O2
#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_003c9d8c(void) { int r; __asm__ volatile ("" : "=r"(r)); return r; }
static int __attribute__((noinline)) stub_003cb2a0(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
int fn_00bc2ef0(void*, void*, u32);
int fn_00bc2f30(void*, int, int);

struct unk_003cbadc_a0 {
    char pad_0[4];
    u32 f_4;
};
int fn_003cbadc(unk_003cbadc_a0* a0, void* a1, int a2) {
    int t0;
    int t2;
    int t5;
    int v0;
    int v4;
    int v9;
    t0 = stub_003c9d8c();
    if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        if ((int)(a2) == (int)(0)) {
            for (v0 = 0; v0 < 20; v0++) {
                if ((int)(FIELD(u32, (char*)a0->f_4 + (int)(v0) * 192, 0)) == (int)(a1)) {
                    fn_00bc2f30((void*)((char*)a0->f_4 + (int)((u32)((int)(v0) * 1) * 192)), (int)(0), (int)(192));
                    t2 = stub_003cb2a0((void*)((int)((u32)((int)(v0) * 1) * 192) + (int)(a0->f_4)));
                    if ((int)((int)(v0) * 1) == (int)(19)) {
                        v4 = (int)(1);
                    } else {
                        fn_00bc2ef0((void*)((int)(a0->f_4) + (int)((u32)((int)(v0) * 1) * 192)), (void*)((int)(a0->f_4) + (int)(((int)((u32)((int)(v0) * 1) << 8) - (int)((u32)((int)(v0) * 1) << 6)) + 192)), (u32)((u32)((int)((u32)(20 - (int)((int)(v0) * 1)) << 8) - (int)((u32)(20 - (int)((int)(v0) * 1)) << 6)) & 0xffffffc0));
                        fn_00bc2f30((void*)(a0->f_4 + 3648), (int)(0), (int)(192));
                        t5 = stub_003cb2a0((void*)(a0->f_4 + 3648));
                        v4 = (int)(1);
                    }
                    return (int)(v4);
                }
            }
        }
        v9 = (int)(1);
    } else {
        v9 = (int)(0);
    }
    return (int)(v9);
}

}
