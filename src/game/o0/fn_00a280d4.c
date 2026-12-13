typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S5;
struct S6;
struct S5 {
    u8 f_0;
    u8 f_1;
};
struct S6 {
    struct S6* f_0;
    struct S6* f_4;
    u32 f_8;
};
extern char G10596[];
extern char G10592[];
struct SG10588 {
    u32 f_0;
};
extern struct SG10588 G10588;
u32 fn_00a294b0(u32);
u32 fn_00a29678(u32, u32, u32);
u32 fn_00a280d4(u32 a0, u32 a1)
{
    u32 l136;
    u32 l132;
    u32 l128;
    u32 l124;
    u32 l120;
    struct S5* l116;
    struct S6* l112;
    l136 = 1;
    l124 = 0;
    l120 = 0;
    l116 = G10596;
    l112 = G10592;
    l132 = ((fn_00a294b0(a0) + 31) >> 5);
    l128 = G10588.f_0;
    goto L_a28158;
L_a28158:;
    if (l120 != 0) goto L_a2818c;
    l124 = l116->f_0;
    l116 = &l116->f_1;
    l120 = 8;
L_a2818c:;
    l112 = (((l124 & 1)) ? l112->f_4 : l112->f_0);
    l124 = (l124 >> 1);
    l120 = (l120 + -1);
    if (l112->f_8 != 0) goto L_a28204;
    return l136;
L_a28204:;
    if (l112->f_8 == -1) goto L_a28158;
    l128 = (l128 + l112->f_8);
    l136 = fn_00a29678(a0, l128, l132);
    if (l136 == 0) goto L_a28278;
    goto L_a28158;
L_a28278:;
    return l136;
}
