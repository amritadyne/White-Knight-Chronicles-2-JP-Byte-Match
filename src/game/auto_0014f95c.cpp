#include "wkc2.h"

extern "C" {


struct rec_0014fca0 { char d[368]; };
struct arr_0014fca0 { rec_0014fca0 r[16]; };
void* fn_0014fca0(arr_0014fca0* a0, u32 a1) {
    if (a1 <= 15) return &a0->r[a1];
    return 0;
}

}
