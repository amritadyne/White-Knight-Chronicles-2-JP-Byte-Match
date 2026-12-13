#include "wkc2.h"

extern "C" {


int fn_00526ba4(int a0, int a1) {
    int v0;
    if ((u32)(a1) <= (u32)(127)) {
        v0 = (int)((int)FIELD(BF8, ((int)(a0) + (int)(a1)), 1633).b5);
    } else {
        v0 = (int)(0);
    }
    return (int)(v0);
}

}
