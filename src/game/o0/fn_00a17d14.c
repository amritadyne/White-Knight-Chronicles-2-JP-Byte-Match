typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S2;
struct S0 {
    char _p0[8];
    struct S2* f_8;
};
struct S2 {
    char _p0[4];
    struct S2* f_4;
    u32 f_8;
};
u32 fn_00a17d14(struct S0* a0, u32 a1)
{
    struct S2* l48;
    l48 = 0;
    a1 = (a1 & 536870911);
    if (a0 == 0) goto L_a17d8c;
    l48 = a0->f_8;
    goto L_a17d8c;
L_a17d64:;
    if (l48->f_8 == a1) goto L_a17d98;
    l48 = l48->f_4;
L_a17d8c:;
    if (l48 != 0) goto L_a17d64;
L_a17d98:;
    return l48;
}
