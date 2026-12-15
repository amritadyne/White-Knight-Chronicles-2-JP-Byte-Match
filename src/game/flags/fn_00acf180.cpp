#include "wkc2.h"

extern "C" {


int fn_00acf180(int a0) {
    int v1;
    int v2;
    int v3;
    if ((int)(a0) != (int)(0)) {
        v1 = (int)(a0);
        v2 = (int)(0);
        do {
            v1 = (int)((u32)(v1) & (u32)(v1 + -1));
            v2 = (int)(v2 + 1);
        } while ((int)(v1) != (int)(0));
        v3 = (int)(v2);
    } else {
        v3 = (int)(0);
    }
    return (int)(v3);
}

}
