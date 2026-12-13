#include "wkc2.h"

extern "C" {


struct e16_19e { char d[16]; };
struct h_19e { e16_19e e[16]; };
void* fn_0019ef48(h_19e* a0, u32 a1) {
    if (a1 < 16) return &a0->e[a1];
    return 0;
}



struct e16_19f { char d[16]; };
struct h_19f { e16_19f e[16]; };
void* fn_0019ef68(h_19f* a0, u32 a1) {
    if (a1 < 16) return &a0->e[a1];
    return 0;
}

}
