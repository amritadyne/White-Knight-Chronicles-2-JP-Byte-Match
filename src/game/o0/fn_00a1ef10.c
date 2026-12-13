typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    void* f_0;
    u32 f_4;
};
extern char G10636[];
void fn_00bcdcb0(u32, void*, void*, void*, void*, void*, void*, void*);
u32 fn_00a1ef10(struct S0* a0, u32 a1, u32 a2)
{
    int l112;
    int l116;
    u32 l120;
    u32 l124;
    u32 l128;
    u32 l132;
    fn_00bcdcb0(a1, G10636, &l112, &l116, &l120, &l124, &l128, &l132);
    a0->f_4 = (l112 * 367);
    a0->f_4 = (a0->f_4 - (((((l116 + 9) / 12) + l112) * 7) / 4));
    a0->f_4 = (a0->f_4 + ((l116 * 275) / 9));
    a0->f_4 = ((a0->f_4 + l120) + 2451513);
    if (l112 <= 69) goto L_a1f098;
    a0->f_4 = (a0->f_4 + -36525);
L_a1f098:;
    if ((int)l124 <= 11) goto L_a1f0d0;
    a0->f_4 = (a0->f_4 + 1);
    l124 = (l124 + -12);
    goto L_a1f0dc;
L_a1f0d0:;
    l124 = (l124 + 12);
L_a1f0dc:;
    a0->f_0 = ((((((l124 << 2) * 15) + l128) << 2) * 15) + l132);
    return a2;
}
