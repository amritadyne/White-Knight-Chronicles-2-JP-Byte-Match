#include "wkc2.h"

extern "C" {

int fn_00c87a30(void*);
void fn_00c90708(u32, u32);

struct unk_00d11770_tm6dc8;
struct unk_00d11770_tm6dc8 {
    u32 f_0;
};
struct unk_00d11770_a0 {
    char pad_0[12];
    u32 f_c;
};
__thread unk_00d11770_tm6dc8 tls_00d11770_0;
int fn_00d11770(unk_00d11770_a0* a0, void* a1) {
    int t1;
    fn_00c90708((u32)((&tls_00d11770_0)->f_0), (u32)(a0->f_c));
    t1 = fn_00c87a30((void*)(a1));
    a0->f_c = (u32)(t1);
    return (int)(t1);
}

}
