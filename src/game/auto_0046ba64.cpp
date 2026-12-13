#include "wkc2.h"

extern "C" {

int fn_0003f3ec(void*, void*);
void* fn_00041bd0(int);

struct unk_0046c0b4_gma08;
struct unk_0046c0b4_gma08_0;
struct unk_0046c0b4_gma08 {
    unk_0046c0b4_gma08_0* f_0;
};
struct rec_0046c0b4 { char pad_0[4]; u32 f_4; char pad_8[20]; };
struct unk_0046c0b4_gma08_0 {
    char pad_0[4];
    rec_0046c0b4* f_4;
    char pad_8[4];
    u32 f_c;
};
extern unk_0046c0b4_gma08 g_0046c0b4_0;
int fn_0046c0b4(int a0) {
    unk_0046c0b4_gma08_0* g = g_0046c0b4_0.f_0;
    rec_0046c0b4* p = &g->f_4[g->f_c];
    void* t0 = fn_00041bd0(a0);
    p->f_4 = fn_0003f3ec(t0, t0);
    return 1;
}


int fn_00041b4c(int);

struct unk_0046bff4_gma08;
struct unk_0046bff4_gma08_0;
struct unk_0046bff4_gma08 {
    unk_0046bff4_gma08_0* f_0;
};
struct rec_0046bff4 { u32 f_0; char pad_4[4]; u32 f_8; u32 f_c; char pad_10[12]; };
struct unk_0046bff4_gma08_0 {
    char pad_0[4];
    rec_0046bff4* f_4;
    char pad_8[4];
    u32 f_c;
};
extern unk_0046bff4_gma08 g_0046bff4_0;
int fn_0046bff4(int a0) {
    unk_0046bff4_gma08_0* g = g_0046bff4_0.f_0;
    rec_0046bff4* p = &g->f_4[g->f_c];
    u32 t0 = fn_00041b4c(a0);
    p->f_8 = (t0 << 8) | 0xff;
    p->f_c = t0;
    return 1;
}



struct unk_0046c05c_gma08;
struct unk_0046c05c_gma08_0;
struct unk_0046c05c_gma08 {
    unk_0046c05c_gma08_0* f_0;
};
struct rec_0046c05c { u32 f_0; char pad_4[4]; u32 f_8; u32 f_c; char pad_10[12]; };
struct unk_0046c05c_gma08_0 {
    char pad_0[4];
    rec_0046c05c* f_4;
    char pad_8[4];
    u32 f_c;
};
extern unk_0046c05c_gma08 g_0046c05c_0;
int fn_0046c05c(int a0) {
    unk_0046c05c_gma08_0* g = g_0046c05c_0.f_0;
    rec_0046c05c* p = &g->f_4[g->f_c];
    u32 t0 = fn_00041b4c(a0);
    p->f_0 = t0;
    return 1;
}

}
