typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S1;
struct S5;
struct S7;
struct S0 {
    char _p0[8];
    struct S7* f_8;
    struct S5* f_12;
};
struct S1 {
    struct S5* f_0;
    struct S7* f_4;
};
struct S5 {
    char _p0[4];
    struct S7* f_4;
};
struct S7 {
    struct S5* f_0;
};
void fn_00a17db4(struct S0* a0, struct S1* a1)
{
    if (a0 == 0) goto L_a17e88;
    if (a1 == 0) goto L_a17e88;
    if (a1->f_4 == 0) goto L_a17e20;
    a1->f_4->f_0 = a1->f_0;
    goto L_a17e38;
L_a17e20:;
    a0->f_12 = a1->f_0;
L_a17e38:;
    if (a1->f_0 == 0) goto L_a17e70;
    a1->f_0->f_4 = a1->f_4;
    goto L_a17e88;
L_a17e70:;
    a0->f_8 = a1->f_4;
L_a17e88:;
}
