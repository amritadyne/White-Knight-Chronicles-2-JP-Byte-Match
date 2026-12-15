#include "wkc2.h"

extern "C" {

void* fn_00096b70(void);
void fn_00bc3a20(void*);
int fn_00bc3a40(void*);

struct unk_0009b800_a0_24;
struct unk_0009b800_a0_24 {
    char pad_0[44];
    u32 f_2c;
};
struct unk_0009b800_a0 {
    char pad_0[36];
    unk_0009b800_a0_24* f_24;
};
void fn_0009b800(unk_0009b800_a0* a0, int a1, int a2) {
    void* t0;
    void* t2;
    int t3;
    if ((int)(a0->f_24) != (int)(0)) {
        t0 = fn_00096b70();
        fn_00bc3a20((void*)(t0));
        a0->f_24->f_2c = (u32)((u32)(a1) | (u32)((u32)(a2) << 16));
        t2 = fn_00096b70();
        t3 = fn_00bc3a40((void*)(t2));
    }
}

}
