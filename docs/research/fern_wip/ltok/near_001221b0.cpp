// flags -O2
#include "wkc2.h"

extern "C" {

int fn_000f5730(void*, int);
bool fn_000f5a78(void*, void*);
int fn_000f70d4(void*);

struct unk_001221b0_a0 {
    char pad_0[17244];
    u8 f_435c;
    char pad_435d[1];
    u16 f_435e;
    u8 f_4360;
    char pad_4361[171];
    float f_440c;
    float f_4410;
    char pad_4414[3788];
    u8 f_52e0;
};
int fn_001221b0(unk_001221b0_a0* a0) {
    int t0;
    int t2;
    if (!(a0->f_440c <= 0.0f)) {
        a0->f_440c = a0->f_440c - 0.033399999141693115f;
        if (!(a0->f_440c <= 0.0f)) {
            return (int)(1);
        }
        t0 = fn_000f5a78((void*)((&a0->f_52e0)), (void*)((&a0->f_4360)));
        if ((int)((u32)(t0) & 0xff) != (int)(0)) {
            a0->f_4410 = 0.0f;
            a0->f_435e = (u16)(3);
            return (int)(1);
        }
        a0->f_435c = (u8)((u32)(t0) & 0xff);
        fn_000f5730((void*)((&a0->f_52e0)), (int)(1));
        return (int)(0);
    }
    t2 = fn_000f70d4((void*)((&a0->f_52e0)));
    if ((int)((u32)(t2) & 0xff) == (int)(0)) {
        return (int)(1);
    }
    a0->f_440c = ((float*)(&a0->f_52e0))[0];
    return (int)(1);
}

}
