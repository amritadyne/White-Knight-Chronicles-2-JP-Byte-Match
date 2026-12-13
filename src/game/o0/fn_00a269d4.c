typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    u32 f_0[1];
};
u32 fn_00a269d4(struct S0* a0)
{
    int l48;
    l48 = 0;
    goto L_a26a2c;
L_a269f4:;
    if (a0->f_0[l48] == 0) goto L_a26a20;
    return 0;
L_a26a20:;
    l48 = (l48 + 1);
L_a26a2c:;
    if (l48 <= 127) goto L_a269f4;
    return 1;
}
