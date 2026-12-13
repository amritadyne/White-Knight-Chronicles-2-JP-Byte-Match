typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    u8 f_0[1];
};
u32 fn_00a179c4(struct S0* a0)
{
    int l48;
    if (a0 == 0) goto L_a17a34;
    l48 = 0;
    goto L_a17a28;
L_a179f0:;
    if (a0->f_0[l48] == 0) goto L_a17a1c;
    return 0;
L_a17a1c:;
    l48 = (l48 + 1);
L_a17a28:;
    if ((u32)l48 <= 63) goto L_a179f0;
L_a17a34:;
    return 1;
}
