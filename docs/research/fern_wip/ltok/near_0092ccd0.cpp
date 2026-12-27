// flags -O2
#include "wkc2.h"

extern "C" {

int fn_0092e1c8(void*);
int fn_0092f1fc(void*);
void fn_00bc8a30(void*, int);
int fn_00bc8aa0(int, u64, u64);
int fn_00bc8ab0(void*, void*);

struct unk_0092ccd0_l;
struct unk_0092ccd0_l {
    u64 f_0;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
};
struct unk_0092ccd0_a0 {
    char pad_0[272];
    u8 f_110;
    char pad_111[4015];
    void* f_10c0;
    void* f_10c4;
    u32 f_10c8;
    u32 f_10cc;
    u32 f_10d0;
};
int fn_0092ccd0(unk_0092ccd0_a0* a0) {
    void* t1;
    int t2;
    int t3;
    void* t5;
    int t6;
    int t7;
    unk_0092ccd0_l l;
    void* v1;
    fn_00bc8a30((void*)((&l.f_c)), (int)(14));
    t1 = (void*)fn_00bc8aa0((int)(212), (u64)((unsigned long long)(l.f_10) | (unsigned long long)((unsigned long long)(l.f_c) << 32)), (u64)(((unsigned long long)(0) & 0xffffffffULL) | (((unsigned long long)(l.f_14) << 32) & 0xffffffff00000000ULL)));
    if ((int)(t1) != (int)(0)) {
        t2 = fn_0092f1fc((void*)(t1));
    }
    a0->f_10c0 = (void*)(t1);
    v1 = (void*)((&a0->f_110));
    FIELD(void*, t1, 36) = (void*)(a0);
    t3 = fn_00bc8ab0((void*)(v1), (void*)(t1));
    a0->f_10d0 = (u32)(t3);
    a0->f_10c8 = (u32)(t3);
    fn_00bc8a30((void*)((&l)), (int)(14));
    t5 = (void*)fn_00bc8aa0((int)(204), (u64)(l.f_0), (u64)(((unsigned long long)(0) & 0xffffffffULL) | (((unsigned long long)(l.f_8) << 32) & 0xffffffff00000000ULL)));
    if ((int)(t5) != (int)(0)) {
        t6 = fn_0092e1c8((void*)(t5));
    }
    a0->f_10c4 = (void*)(t5);
    FIELD(void*, t5, 36) = (void*)(a0);
    t7 = fn_00bc8ab0((void*)(v1), (void*)(t5));
    a0->f_10cc = (u32)(t7);
    return (int)(0);
}

}
