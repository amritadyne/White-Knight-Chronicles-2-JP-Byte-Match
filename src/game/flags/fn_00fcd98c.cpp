#include "wkc2.h"

extern "C" {

void* fn_01057264(u32, int, int);
void fn_010574d4(void*, int, int);

struct unk_00fcd98c_tm6dc8;
struct unk_00fcd98c_tm6dc8 {
    u32 f_0;
};
struct unk_00fcd98c_a0 {
    void* f_0;
    u32 f_4;
    u32 f_8;
};
__thread unk_00fcd98c_tm6dc8 tls_00fcd98c_0;
void fn_00fcd98c(unk_00fcd98c_a0* a0) {
    void* t0;
    t0 = fn_01057264((u32)((&tls_00fcd98c_0)->f_0), (int)(192), (int)(24));
    a0->f_0 = (void*)(t0);
    fn_010574d4((void*)(t0), (int)(255), (int)(64));
    a0->f_4 = (u32)(0);
    a0->f_8 = (u32)(15);
}

}
