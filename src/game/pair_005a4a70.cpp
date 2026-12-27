#include "wkc2.h"

extern "C" {

u32 fn_00423c50(void*, void*, u32);
int fn_004315e4(void*);
int fn_004318b0(void*, void*);

struct unk_005a4a70_l;
struct unk_005a4a70_l {
    u32 f_0;
    char pad_4[12];
    u32 f_10;
};
struct unk_005a4a70_a0 {
    u32 f_0;
};
long fn_005a4a70(unk_005a4a70_a0* a0, u32 a1) {
    int t1, t2;
    unk_005a4a70_l l;
    if (!(((a0->f_0)) == (s16)(0))) {
        __typeof__((u32)(1223850265)) r_2 = (u32)(1223850265);
        __typeof__((u32)(1223850265)) r_0 = (r_2);
        fn_00423c50((void*)((&l.f_10)), (void*)(a0), r_0); __typeof__(l.f_10) x_0 = l.f_10; int x_1 = x_0;
        l.f_0 = (x_1);
        if ((int)(((fn_004315e4((void*)((&l))))) & 0xff) == (int)(0)) {
            __typeof__((int)(0)) r_1 = (0);
            return r_1;
        }
        t2 = fn_004318b0((void*)((&l)), (void*)(a1));
        return (int)((int)((u32)(t2) & 0xffff));} else {
        return (u32)(0);
    }}

}
