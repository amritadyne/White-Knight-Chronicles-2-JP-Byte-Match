#include "wkc2.h"

extern "C" {

int fn_00032510_2(int, void*);
void* fn_00032510(int, void*);
int fn_00bc2f30(void*, int, int);

struct unk_0040ddd0_a1 {
    char pad_0[4];
    u32 f_4;
};
int fn_0040ddd0(void* a0, unk_0040ddd0_a1* a1) {
    void* t0;
    int t1;
    int t2;
    if ((int)(a1->f_4) != (int)(0)) {
        t0 = fn_00032510((int)(8864), (void*)(a1->f_4));
        if ((int)(t0) != (int)(0)) {
            t1 = fn_00bc2f30((void*)(t0), (int)(0), (int)(8864));
        }
        FIELD(void*, a0, 4) = (void*)(t0);
        if ((int)(a1->f_4) != (int)(0)) {
            t2 = fn_00032510_2((int)(6480), (void*)(a1->f_4));
            FIELD(u32, a0, 8) = (u32)(t2);
        }
    }
    fn_00bc2f30((void*)(FIELD(u32, a0, 4)), (int)(0), (int)(8864));
    fn_00bc2f30((void*)(FIELD(u32, a0, 8)), (int)(0), (int)(6480));
    return (int)(1);
}

}
