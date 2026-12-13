typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S2;
struct S0 {
    char _p0[8];
    struct S2* f_8;
    struct S2* f_12;
};
struct S2 {
    struct S2* f_0;
    struct S2* f_4;
};
void fn_00a17c54(struct S0* a0, struct S2* a1)
{
    if (a0 == 0) goto L_a17d04;
    a1->f_4 = 0;
    if (a0->f_8 == 0) goto L_a17cd4;
    a1->f_0 = a0->f_12;
    a1->f_0->f_4 = a1;
    goto L_a17cf4;
L_a17cd4:;
    a0->f_8 = a1;
    a1->f_0 = 0;
L_a17cf4:;
    a0->f_12 = a1;
L_a17d04:;
}
