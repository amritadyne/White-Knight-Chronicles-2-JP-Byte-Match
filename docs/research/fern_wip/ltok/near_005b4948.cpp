// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_003f4c58(u32);
void* fn_0054bb68(void);
int fn_0054bb74(void);
void* fn_0054bf80(void);
u32 fn_0054fc20(void);
void* fn_005a611c(void);
int fn_00bc7310(void*);

struct unk_005b4948_g1a94;
struct unk_005b4948_g1a94_0;
struct unk_005b4948_g1a94_0_6c;
struct unk_005b4948_g1a94_0_6c_8;
struct unk_005b4948_g1a94 {
    unk_005b4948_g1a94_0* f_0;
};
struct unk_005b4948_g1a94_0 {
    char pad_0[108];
    unk_005b4948_g1a94_0_6c* f_6c;
};
struct unk_005b4948_g1a94_0_6c {
    char pad_0[8];
    unk_005b4948_g1a94_0_6c_8* f_8;
};
struct unk_005b4948_g1a94_0_6c_8 {
    char pad_0[284];
    u32 f_11c;
};
extern unk_005b4948_g1a94 g_005b4948_0;
void* fn_005b4948(void) {
    void* t0;
    int t1;
    int t2;
    void* t3;
    void* t4;
    void* t5;
    int t6;
    int t7;
    int t8;
    t0 = fn_0054bf80();
    if ((int)(FIELD(u8, t0, 8)) == (int)(0)) {
        return (void*)(t0);
    }
    FIELD(u8, t0, 8) = (u8)(0);
    t1 = fn_0054bb74();
    if ((int)((u32)(t1) & 0xff) == (int)(0)) {
        t2 = fn_0054fc20();
        return (void*)(t2);
    }
    t3 = fn_003f4c58((u32)((&g_005b4948_0)->f_0->f_6c->f_8->f_11c));
    t4 = fn_005a611c();
    t5 = fn_0054bb68();
    t6 = fn_00bc7310((void*)(t5));
    if ((int)(t6) != (int)(0)) {
        t7 = fn_0054fc20();
        return (void*)(t7);
    }
    FIELD(u32, t4, 40) = (u32)(FIELD(u32, t3, 104));
    t8 = fn_0054fc20();
    return (void*)(t8);
}

}
