#include "wkc2.h"

extern "C" {

int fn_006abb80(u32);
int fn_006abbd8(u32);

struct unk_0079a92c_a0 {
    char pad_0[36];
    u32 f_24;
};
int fn_0079a92c(unk_0079a92c_a0* a0) {
    int t0;
    int t1;
    t0 = fn_006abb80((u32)(a0->f_24));
    if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        return (int)(1);
    }
    t1 = fn_006abbd8((u32)(a0->f_24));
    return (int)((int)((u32)(t1) & 0xff));
}

}
