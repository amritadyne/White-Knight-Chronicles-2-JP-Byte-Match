typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S2;
struct S2 {
    char _p0[4];
    struct S2* f_4;
    char _p8[96];
    u8 f_104;
};
extern struct S2* G10652;
extern struct S2* G10648;
u32 stub_00a1ccd0(void* p0, u32 p1) { return 0; }
u32 fn_00a1cd3c(u32 a0)
{
    struct S2* l112;
    l112 = G10652;
    goto L_a1cdc4;
L_a1cd68:;
    if (stub_00a1ccd0(&l112->f_104, a0) != 0) goto L_a1cda0;
    return l112;
L_a1cda0:;
    l112 = l112->f_4;
    if (l112 == G10652) goto L_a1cdd0;
L_a1cdc4:;
    if (l112 != 0) goto L_a1cd68;
L_a1cdd0:;
    l112 = G10648;
    goto L_a1ce3c;
L_a1cde0:;
    if (stub_00a1ccd0(&l112->f_104, a0) != 0) goto L_a1ce18;
    return l112;
L_a1ce18:;
    l112 = l112->f_4;
    if (l112 == G10648) goto L_a1ce48;
L_a1ce3c:;
    if (l112 != 0) goto L_a1cde0;
L_a1ce48:;
    return 0;
}
