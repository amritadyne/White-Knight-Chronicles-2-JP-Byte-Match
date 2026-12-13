typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    u32 f_0;
};
struct SG10624 {
    u32 f_0;
};
extern struct SG10624 G10624;
void fn_00a21ae4(struct S0* a0)
{
    if ((u16)((*(u16*)&G10624.f_0 >> 8)) != 35) goto L_a21b2c;
    a0->f_0 = 1;
    goto L_a21b3c;
L_a21b2c:;
    a0->f_0 = 0;
L_a21b3c:;
}
