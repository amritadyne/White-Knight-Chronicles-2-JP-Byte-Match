typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S2;
struct S2 {
    u32 f_0;
    u32 f_4;
    u8 f_8;
    char _p9[15];
    u8 f_24;
};
extern char G10632[];
u32 fn_00bcdc70(u32, void*, u32);
u32 fn_00a1ff20(u32 a0, u32 a1)
{
    struct S2* l112;
    l112 = G10632;
    goto L_a1ffc4;
L_a1ff50:;
    if (l112->f_4 != a1) goto L_a1ffb8;
    if (fn_00bcdc70(a0, &l112->f_8, a1) != 0) goto L_a1ffb8;
    return l112->f_0;
L_a1ffb8:;
    l112 = &l112->f_24;
L_a1ffc4:;
    if (l112->f_0 != 0) goto L_a1ff50;
    return 0;
}
