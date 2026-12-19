#include "wkc2.h"

extern "C" {


int fn_000fa134(int a0) {
    int v0;
    int v2;
    if ((int)(a0) > (int)(0)) {
        for (v0 = 0; v0 < 31; v0++) {
            if ((int)((u32)((int)(a0) >> (int)((int)(v0) * 1)) & 0x1) != (int)(0)) {
                return (int)((int)(v0 + 1) * 1);
            }
        }
        v2 = (int)((int)(v0) * 1);
    } else {
        v2 = (int)(0);
    }
    return (int)(v2);
}

}
