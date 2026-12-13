typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_12;
    u32 f_16;
    u32 f_20;
    u32 f_24;
    u32 f_28;
};
void fn_00a3fdbc(void*, int);
u32 fn_00a17a54(void)
{
    struct S0* l116;
    struct S0* l112;
    l112 = 0;
    fn_00a3fdbc(&l116, 32);
    l112 = l116;
    if (l112 == 0) goto L_a17b1c;
    l112->f_0 = 0;
    l112->f_4 = 0;
    l112->f_16 = 0;
    l112->f_20 = 0;
    l112->f_24 = 0;
    l112->f_28 = 0;
    l112->f_8 = 0;
    l112->f_12 = 1;
L_a17b1c:;
    return l112;
}
