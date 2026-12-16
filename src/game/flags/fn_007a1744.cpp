#include "wkc2.h"

extern "C" {

int fn_006abb80(u32);
int fn_006abbd8(u32);

struct unk_007a1744_a0 {
    char pad_0[536];
    u32 f_218;
};
int fn_007a1744(unk_007a1744_a0* a0) {
    int t0;
    int t1;
    t0 = fn_006abb80((u32)(a0->f_218));
    if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        return (int)(1);
    }
    t1 = fn_006abbd8((u32)(a0->f_218));
    return (int)((int)((u32)(t1) & 0xff));
}

}
