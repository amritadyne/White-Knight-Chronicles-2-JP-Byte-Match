typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S2;
struct S2 {
    u32 f_0;
    u32 f_4;
};
void fn_00a26d94(struct S2* a0, u32 a1)
{
    u32 l52;
    struct S2* l48;
    l48 = a0;
    l52 = 0;
    goto L_a26e54;
L_a26dc4:;
    if (l52 == 0) goto L_a26e04;
    l48->f_0 = (l48->f_0 + 1);
    if (l48->f_0 != 0) goto L_a26e60;
    goto L_a26e3c;
L_a26e04:;
    l48->f_0 = (l48->f_0 + a1);
    if (l48->f_0 >= a1) goto L_a26e60;
L_a26e3c:;
    l52 = (l52 + 1);
    l48 = &l48->f_4;
L_a26e54:;
    if (l52 <= 127) goto L_a26dc4;
L_a26e60:;
}
