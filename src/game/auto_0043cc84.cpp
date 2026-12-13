#include "wkc2.h"

extern "C" {

int fn_00041b4c(int);

struct unk_0043cd80_gmb4c;
struct unk_0043cd80_gmb4c_0;
struct unk_0043cd80_gmb4c {
    unk_0043cd80_gmb4c_0* f_0;
};
struct rec_0043cd80 { char pad_0[20]; u32 f_14; char pad_18[32]; };
struct unk_0043cd80_gmb4c_0 {
    char pad_0[4];
    rec_0043cd80* f_4;
    char pad_8[4];
    u32 f_c;
};
extern unk_0043cd80_gmb4c g_0043cd80_0;
int fn_0043cd80(int a0) {
    unk_0043cd80_gmb4c_0* g = g_0043cd80_0.f_0;
    rec_0043cd80* p = &g->f_4[g->f_c];
    p->f_14 = fn_00041b4c(a0);
    return 1;
}

}
