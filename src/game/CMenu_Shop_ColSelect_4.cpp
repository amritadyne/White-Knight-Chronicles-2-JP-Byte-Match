#include "wkc2.h"

extern "C" {


struct unk_0083d880_gm7acc;
struct unk_0083d880_gm7acc_0;
struct unk_0083d880_gm7acc_0_78;
struct unk_0083d880_gm7acc {
    unk_0083d880_gm7acc_0* f_0;
};
struct unk_0083d880_gm7acc_0 {
    char pad_0[120];
    unk_0083d880_gm7acc_0_78* f_78;
};
struct unk_0083d880_gm7acc_0_78 {
    char pad_0[6048];
    u64 f_17a0;
};
extern unk_0083d880_gm7acc g_0083d880_0;
int fn_0083d880(void) {
    int v1;
    if ((int)((&g_0083d880_0)->f_0->f_78) != (int)(0)) {
        v1 = (int)((&g_0083d880_0)->f_0->f_78->f_17a0 >> 63);
    } else {
        v1 = (int)(0);
    }
    return (int)(v1);
}

}
