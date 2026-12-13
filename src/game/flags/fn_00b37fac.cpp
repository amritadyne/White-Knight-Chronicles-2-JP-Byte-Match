#include "wkc2.h"

extern "C" {


u32 fn_00b37fac(int a0, int a1) {
    return (u32)((u32)((int)((int)(a1) * (int)((u32)(a0) << 4)) + (int)((u32)((int)((int)((u32)(a0) << 7) - (int)((u32)(a0) << 4)) + (int)(((u32)(a0) << 2) + 15)) & 0xfffffff0)) & 0xfffffff0);
}

}
