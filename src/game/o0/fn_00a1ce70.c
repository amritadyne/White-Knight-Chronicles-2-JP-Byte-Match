typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S1;
struct S0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_12;
    u32 f_16;
};
struct S1 {
    u8 f_0;
    u8 f_1;
};
u32 fn_00a1ce70(struct S0* a0, struct S1* a1)
{
    u32 l48;
    l48 = 0;
    a0->f_0 = a1->f_0;
    a1 = &a1->f_1;
    l48 = (l48 + 1);
    a0->f_4 = (a0->f_0 & 192);
    a0->f_8 = (a0->f_0 & 32);
    a0->f_12 = (a0->f_0 & 31);
    if (a0->f_0 == 0) goto L_a1d064;
    a0->f_16 = a1->f_0;
    a1 = &a1->f_1;
    l48 = (l48 + 1);
    if ((a0->f_16 & 128) == 0) goto L_a1d064;
    if (a0->f_16 != 129) goto L_a1cfc8;
    a0->f_16 = a1->f_0;
    a1 = &a1->f_1;
    l48 = (l48 + 1);
    goto L_a1d064;
L_a1cfc8:;
    if (a0->f_16 != 130) goto L_a1d064;
    a0->f_16 = a1->f_0;
    a1 = &a1->f_1;
    a0->f_16 = (a0->f_16 << 8);
    a0->f_16 = (a0->f_16 + a1->f_0);
    a1 = &a1->f_1;
    l48 = (l48 + 2);
L_a1d064:;
    if (a0->f_0 != 3) goto L_a1d0b8;
    if (a1->f_0 != 0) goto L_a1d0b8;
    a0->f_16 = (a0->f_16 + -1);
    l48 = (l48 + 1);
L_a1d0b8:;
    return l48;
}
