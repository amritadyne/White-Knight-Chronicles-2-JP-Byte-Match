#include "wkc2.h"

extern "C" {


struct rec_0014d9d0 { char d[32]; };
struct arr_0014d9d0 { rec_0014d9d0 r[8]; };
void* fn_0014d9d0(arr_0014d9d0* a0, u32 a1) {
    if (a1 <= 7) return &a0->r[a1];
    return 0;
}

}
