#include "wkc2.h"

extern "C" {


int fn_00b5a404(int a0) {
    if ((int)(a0) != (int)(1)) {
        return (int)((int)(((u32)(-__builtin_abs((int)((u32)(a0) ^ 0x2))) >> 30) & 0x2));
    }
    return (int)(1);
}

}
