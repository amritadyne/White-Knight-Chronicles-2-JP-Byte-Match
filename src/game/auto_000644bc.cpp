#include "wkc2.h"
extern "C" {
int fn_00064c10(void* a0, int a1) {
    int v0;
    if (a1 != 6) {
        if (a1 == 7) return -255;
        for (v0 = 0; v0 < 6; v0++)
            if (FIELD(int, (char*)a0 + v0 * 48, 0) == a1) return v0;
    }
    return -1;
}
}
