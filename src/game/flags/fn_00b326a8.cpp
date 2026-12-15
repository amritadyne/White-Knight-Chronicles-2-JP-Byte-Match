#include "wkc2.h"

extern "C" {


u32 fn_00b326a8(int a0, int a1) {
    return (u32)((u32)((int)((int)(a1) * (int)((u32)(a0 + 127) & 0xffffff80)) + (int)((u32)(((int)((u32)(a1) << 4) - (int)((u32)(a1) << 2)) + 127) & 0xffffff80)) & 0xffffff80);
}

}
