#include "wkc2.h"

extern "C" {


void* fn_0007c0cc(int a0, int a1) {
    int v0;
    int v1;
    if ((u32)(a0) > (u32)(1)) {
        v0 = (int)(1);
        do {
            v0 = (int)((int)(v0) * (int)(a1));
        } while ((u32)(a0) > (u32)(v0));
        v1 = (int)(v0);
    } else {
        v1 = (int)(1);
    }
    return (void*)(v1);
}

}
