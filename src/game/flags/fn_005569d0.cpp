#include "wkc2.h"

extern "C" {

void* fn_005a5e48(int, int);
void* fn_005b0088(void*);

int fn_005569d0(int a0) {
    void* t0;
    void* t1;
    int v0;
    int v1;
    t0 = fn_005a5e48((int)(a0), (int)(0));
    if ((int)(t0) != (int)(0)) {
        t1 = fn_005b0088((void*)(t0));
        if ((int)(t1) != (int)(0)) {
            v0 = (int)(((u32)(FIELD(u16, t1, 0)) >> 14) & 0x1);
        } else {
            v0 = (int)(0);
        }
        v1 = (int)(v0);
    } else {
        v1 = (int)(0);
    }
    return (int)(v1);
}

}
