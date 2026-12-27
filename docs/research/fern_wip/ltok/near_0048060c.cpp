// flags -O2
#include "wkc2.h"

extern "C" {

int fn_0037a360(void*);
static int __attribute__((noinline)) stub_00480508(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

struct unk_0048060c_a0 {
    char pad_0[232];
    u32 f_e8;
    char pad_ec[72];
    u32 f_134;
};
void* fn_0048060c(unk_0048060c_a0* a0, void* a1) {
    int t0;
    void* t1;
    if ((int)(a0->f_e8) == (int)(0)) {
        return (void*)(0);
    }
    t0 = fn_0037a360((void*)(a0->f_e8));
    if ((int)((u32)(t0) & 0xff) == (int)(0)) {
        return (void*)(0);
    }
    if ((int)(a0->f_134) == (int)(0)) {
        return (void*)(0);
    }
    t1 = (void*)stub_00480508((void*)(a0), (void*)(a1));
    if ((int)(t1) != (int)(0)) {
        if ((int)(FIELD(u32, t1, 8)) != (int)(0)) {
            if ((int)(t1) + 8 != (int)(0)) {
                return (void*)((char*)t1 + 8);
            }
        }
    }
    return (void*)(a0->f_134 + 44);
}

}
