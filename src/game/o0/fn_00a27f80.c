typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    u32 f_0[1];
};
struct SG10600 {
    u32 f_0;
};
extern struct SG10600 G10600;
void fn_00a40690(int);
u32 fn_00a406b4(void);
void fn_00a27f80(struct S0* a0, u32 a1)
{
    int l112;
    l112 = 0;
    if (a1 <= 4096) goto L_a27fc4;
    a1 = 4096;
L_a27fc4:;
    if (G10600.f_0 != 0) goto L_a28034;
    G10600.f_0 = 1;
    fn_00a40690(783527543);
    goto L_a28034;
L_a27ff4:;
    a0->f_0[l112] = fn_00a406b4();
    l112 = (l112 + 1);
    a1 = (a1 + -32);
L_a28034:;
    if (a1 > 32) goto L_a27ff4;
    a0->f_0[l112] = ((fn_00a406b4() | 0x80000000) >> (32 - a1));
    l112 = (l112 + 1);
    goto L_a280ac;
L_a28084:;
    a0->f_0[l112] = 0;
    l112 = (l112 + 1);
L_a280ac:;
    if ((u32)l112 <= 127) goto L_a28084;
}
