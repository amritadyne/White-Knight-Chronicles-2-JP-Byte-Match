// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_00a0b4ac(int);
void* fn_00a2e6f8(void*);
void* fn_00a329c8(int);
void* fn_00a32a04(void);

struct unk_00a0a7a8_a0 {
    u32 f_0;
};
void* fn_00a0a7a8(unk_00a0a7a8_a0* a0, u32 a1) {
    void* t0;
    void* t1;
    int t2;
    void* t3;
    void* t4;
    void* t5;
    void* t6;
    if ((u32)(a0) != (u32)(0)) {
        a0->f_0 = (u32)(0);
        t0 = fn_00a32a04();
        t1 = fn_00a2e6f8((void*)(t0));
        if ((int)(t1) != (int)(0)) {
            return (void*)(t1);
        }
        t2 = (int)fn_00a0b4ac((int)((int)a1));
        if ((int)(t2) != (int)(0)) {
            a0->f_0 = (u32)(t2 + 8);
            t3 = fn_00a329c8((int)(t2 + 8));
            t4 = fn_00a2e6f8((void*)(t3));
            return (void*)(t4);
        } else {
            t5 = fn_00a329c8((int)(t2 + 8));
            t6 = fn_00a2e6f8((void*)(t5));
            return (void*)(t6);
        }
    }
    return (void*)(3);
}

}
