// fn_00b4a48c, fn_00b4a524 by hand (Lark): a loop over 12-byte records
// from begin to begin + count, typed pointers (the lift's byte-stepped
// u32 pointer compares its registers the other way round).
#include "wkc2.h"

extern "C" {

void fn_00b79c10(void*, u32, u32);
void fn_00b82fa0(void*);

struct unk_00b4a48c_a1_4;
struct unk_00b4a48c_a1_4 {
    char pad_0[100];
    u32 f_64;
};
struct unk_00b4a48c_a0 {
    char pad_0[36];
    u8 f_24;
};
struct unk_00b4a48c_a1 {
    char pad_0[4];
    unk_00b4a48c_a1_4* f_4;
};
struct E12 { u32 a; u32 b; u32 c; };
void fn_00b4a48c(unk_00b4a48c_a0* a0, unk_00b4a48c_a1* a1) {
    unk_00b4a48c_a1_4* v0 = (unk_00b4a48c_a1_4*)(a1->f_4);
    E12* p = (E12*)(((u32*)(&a0->f_24))[2]);
    E12* end = p + ((u32*)(&a0->f_24))[1];
    for (; p != end; ++p) {
        fn_00b79c10((void*)(v0), p->a, p->c);
    }
    fn_00b82fa0((void*)(v0->f_64 + 24));
}

}

extern "C" {

void fn_00b78810(void*, u32, void*);

struct unk_00b4a524_a1_4;
struct unk_00b4a524_a1_4 {
    char pad_0[100];
    u32 f_64;
};
struct unk_00b4a524_a0 {
    char pad_0[36];
    u8 f_24;
};
struct unk_00b4a524_a1 {
    char pad_0[4];
    unk_00b4a524_a1_4* f_4;
};
void fn_00b4a524(unk_00b4a524_a0* a0, unk_00b4a524_a1* a1) {
    unk_00b4a524_a1_4* v0 = (unk_00b4a524_a1_4*)(a1->f_4);
    E12* p = (E12*)(((u32*)(&a0->f_24))[2]);
    E12* end = p + ((u32*)(&a0->f_24))[1];
    for (; p != end; ++p) {
        fn_00b78810((void*)(v0), p->a, (void*)&p->c);
        fn_00b79c10((void*)(v0), p->a, p->b);
    }
    fn_00b82fa0((void*)(v0->f_64 + 24));
}

}
