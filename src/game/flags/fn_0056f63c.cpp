#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_0056f530(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
int fn_00571988(u32, void*);
void* fn_0057236c(u32, u8);

struct unk_0056f63c_a0_0;
struct unk_0056f63c_a0_0 {
    char pad_0[4];
    u8 f_4;
};
struct unk_0056f63c_a0 {
    unk_0056f63c_a0_0* f_0;
    u32 f_4;
};
int fn_0056f63c(unk_0056f63c_a0* a0) {
    int t0;
    void* t1;
    int t2;
    t0 = stub_0056f530((void*)(a0));
    if ((int)((u32)(t0) & 0xff) != (int)(2)) {
        t1 = fn_0057236c((u32)(a0->f_4), (u8)(a0->f_0->f_4));
        if ((int)(t1) == (int)(0)) {
            return (int)(1);
        }
        t2 = fn_00571988((u32)(a0->f_4), (void*)(t1));
        return (int)((int)(((u32)(t2) >> 7) & 0x1));
    }
    return (int)(0);
}

}
