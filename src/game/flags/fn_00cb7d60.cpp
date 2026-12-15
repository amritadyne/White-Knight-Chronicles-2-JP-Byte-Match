#include "wkc2.h"

extern "C" {


int fn_00cb7d60(int a0) {
    int v0;
    int v1;
    if ((int)(a0) > (int)(4)) {
        v0 = (int)(4);
        do {
            v0 = (int)((u32)(v0) << 1);
        } while ((int)(a0) > (int)(v0));
        v1 = (int)((u32)(v0) << 4);
    } else {
        v1 = (int)(64);
    }
    return (int)(v1);
}

}
