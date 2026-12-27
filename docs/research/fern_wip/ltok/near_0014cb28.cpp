// flags -O2
#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_0014c370(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
void fn_0105af28(void*);
void* fn_0105b188(void*);

struct unk_0014cb28_a0 {
    char pad_0[272];
    u64 f_110;
    char pad_118[8];
    u8 f_120;
    char pad_121[23];
    u32 f_138;
};
int fn_0014cb28(unk_0014cb28_a0* a0, void* a1) {
    int t0;
    int t1;
    if ((int)(a0->f_138) == (int)(0)) {
        if ((long long)((u32)(a0->f_110 >> 63)) == 0) {
            return (int)(0);
        }
        t0 = (int)fn_0105b188((void*)((&a0->f_120)));
        if ((int)(t0) != (int)(0)) {
            return (int)(0);
        }
        t1 = stub_0014c370((void*)(a0), (void*)(a1));
        fn_0105af28((void*)((&a0->f_120)));
        return (int)((int)((u32)(-__builtin_abs((int)(t1))) >> 31));
    }
    return (int)(0);
}

}
