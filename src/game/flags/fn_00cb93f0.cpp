#include "wkc2.h"

extern "C" {

int fn_00c8f588(u32, int, int);
void fn_00cb8300(void*);

struct unk_00cb93f0_tm6dc8;
struct unk_00cb93f0_tm6dc8 {
    u32 f_0;
};
struct unk_00cb93f0_a0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
};
__thread unk_00cb93f0_tm6dc8 tls_00cb93f0_0;
void fn_00cb93f0(unk_00cb93f0_a0* a0, int a1) {
    int t0;
    int v0;
    int v1;
    int v2;
    a0->f_4 = (u32)(0);
    if ((int)((u32)(a1) << 1) > (int)(8)) {
        v0 = (int)(8);
        do {
            v0 = (int)((u32)(v0) << 1);
        } while ((int)((u32)(a1) << 1) > (int)(v0));
        v1 = (int)((u32)(v0) << 3);
        v2 = (int)(v0 + -1);
    } else {
        v1 = (int)(64);
        v2 = (int)(7);
    }
    t0 = fn_00c8f588((u32)((&tls_00cb93f0_0)->f_0), (int)(v1), (int)(24));
    a0->f_8 = (u32)(v2);
    a0->f_0 = (u32)(t0);
    fn_00cb8300((void*)(a0));
}

}
