#include "wkc2.h"

extern "C" {

int fn_006ada3c(u32);

struct unk_006e5aa8_a0 {
    char pad_0[588];
    u32 f_24c;
};
extern char g_006e5aa8_0[];
extern char g_006e5aa8_1[];
int fn_006e5aa8(unk_006e5aa8_a0* a0, int a1) {
    int t0;
    t0 = fn_006ada3c((u32)(a0->f_24c));
    if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        switch (a1) {
        case 0:
            return (int)(0);
            break;
        case 1:
            return (int)(1);
            break;
        case 2:
            return (int)(2);
            break;
        case 3:
            return (int)(3);
            break;
        case 5:
            return (int)(5);
            break;
        case 6:
            return (int)(6);
            break;
        case 4:
            return (int)(4);
            break;
        default:
            return (int)(-1);
            break;
        }
    } else {
        switch (a1) {
        case 0:
            return (int)(0);
            break;
        case 1:
            return (int)(1);
            break;
        case 2:
            return (int)(2);
            break;
        case 3:
            return (int)(3);
            break;
        case 4:
            return (int)(5);
            break;
        case 5:
            return (int)(6);
            break;
        default:
            return (int)(-1);
            break;
        }
    }
}

}
