typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S2;
struct S2 {
    char _p0[20];
    u32 f_20;
};
struct S2* fn_00a3eed0(u32);
void fn_00a185d8(u32 a0, u32 a1)
{
    struct S2* l112;
    l112 = fn_00a3eed0(a0);
    if (l112 == 0) goto L_a18634;
    l112->f_20 = a1;
L_a18634:;
}
