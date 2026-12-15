#include "wkc2.h"

extern "C" {

int fn_00bc8150(void*, u32, int);

struct unk_0088ddd8_a2 {
    char pad_0[404];
    u32 f_194;
};
int fn_0088ddd8(int a0, int a1, unk_0088ddd8_a2* a2) {
    int t0;
    if ((int)(a2) != (int)(0)) {
        t0 = fn_00bc8150((void*)(a2), (u32)(a2->f_194), (int)(71));
        if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        } else {
            return (int)(3);
        }
    }
    return (int)(2);
}

}
