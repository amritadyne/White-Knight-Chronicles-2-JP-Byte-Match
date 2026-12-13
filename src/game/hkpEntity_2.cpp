#include "wkc2.h"

extern "C" {


struct rec_00df3190 { u32 p; char pad[44]; };
struct arr_00df3190 { rec_00df3190* data; u16 n; u16 cap; };
struct unk_00df3190_a0 { char pad_0[168]; arr_00df3190 f_a8; u32* f_b0; };
void* fn_00df3190(unk_00df3190_a0* a0, int a1) {
    arr_00df3190* t = &a0->f_a8;
    if (a1 < t->n) return (void*)t->data[a1].p;
    return (void*)a0->f_b0[a1 - t->n];
}



struct rec_00df313c { u32 p; char pad[44]; };
struct arr_00df313c { rec_00df313c* data; u16 n; u16 cap; };
struct unk_00df313c_a0 { char pad_0[168]; arr_00df313c f_a8; u32* f_b0; };
void* fn_00df313c(unk_00df313c_a0* a0, int a1) {
    arr_00df313c* t = &a0->f_a8;
    if (a1 < t->n) return (void*)t->data[a1].p;
    return (void*)a0->f_b0[a1 - t->n];
}

}
