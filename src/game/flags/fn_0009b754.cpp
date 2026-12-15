#include "wkc2.h"

extern "C" {

void* fn_00096b70_2(void);
int fn_00096b70(void);
int fn_00bc3a20(void*);
int fn_00bc3a40(void*);
int fn_00bc3c70(void*, void*);

struct unk_0009b754_a0_24;
struct unk_0009b754_a0_24 {
    char pad_0[8];
    u32 f_8;
};
struct unk_0009b754_a0 {
    char pad_0[36];
    unk_0009b754_a0_24* f_24;
};
void fn_0009b754(unk_0009b754_a0* a0) {
    int t0;
    void* t1;
    int t2;
    void* t3;
    int t4;
    void* t5;
    int t6;
    t0 = fn_00096b70();
    if ((int)(t0) != (int)(0)) {
        t1 = fn_00096b70_2();
        t2 = fn_00bc3a20((void*)(t1));
        if ((int)(a0->f_24->f_8) != (int)(0)) {
            t3 = fn_00096b70_2();
            t4 = fn_00bc3c70((void*)(t3), (void*)(a0->f_24));
        }
        t5 = fn_00096b70_2();
        t6 = fn_00bc3a40((void*)(t5));
    }
}

}
