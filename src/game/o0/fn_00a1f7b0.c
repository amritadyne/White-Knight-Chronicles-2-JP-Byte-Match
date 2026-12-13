typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S8;
struct S8 {
    char _p0[8];
    struct S8* f_8;
    char _p12[8];
    u32 f_20;
    char _p24[16];
    u32 f_40;
    char _p44[12];
    u32 f_56;
    u32 f_60;
    char _p64[40];
    u8 f_104;
    char _p105[79];
    u8 f_184;
};
u32 stub_00a1ccd0(void* p0, void* p1) { return 0; }
struct S8* stub_00a1cd3c(void* p0) { return 0; }
u32 stub_00a1f370(void* p0, void* p1) { return 0; }
u32 stub_00a1f7b0(void* p0) { return 0; }
u32 fn_00a1f7b0(struct S8* a0)
{
    int l124;
    int l120;
    u32 l116;
    struct S8* l112;
    if (a0 != 0) goto L_a1f7e4;
    return 512;
L_a1f7e4:;
    if ((a0->f_20 & 4) == 0) goto L_a1f810;
    return a0->f_20;
L_a1f810:;
    if (a0->f_40 == 0) goto L_a1f914;
    l124 = (a0->f_40 / 86400);
    l120 = ((a0->f_40 - (l124 * 86400)) + 43200);
    l124 = (l124 + 2440587);
    if ((u32)l120 <= 86399) goto L_a1f8b0;
    l124 = (l124 + 1);
    l120 = (l120 + -86400);
L_a1f8b0:;
    if (l124 < a0->f_60) goto L_a1f914;
    if (l124 > a0->f_60) goto L_a1f8f8;
    if (l120 < a0->f_56) goto L_a1f914;
L_a1f8f8:;
    a0->f_20 = (a0->f_20 | 256);
L_a1f914:;
    if (a0->f_8 != 0) goto L_a1fb04;
    if (stub_00a1ccd0(&a0->f_104, &a0->f_184) != 0) goto L_a1f980;
    a0->f_20 = (a0->f_20 | 64);
    l112 = a0;
    goto L_a1f9bc;
L_a1f980:;
    a0->f_20 = (a0->f_20 & -65);
    l112 = stub_00a1cd3c(&a0->f_184);
L_a1f9bc:;
    a0->f_8 = l112;
    if (l112 == 0) goto L_a1faac;
    if (stub_00a1f370(a0, l112) != 0) goto L_a1faac;
    if ((a0->f_20 & 64) == 0) goto L_a1fa8c;
    a0->f_20 = (a0->f_20 & -25);
    a0->f_20 = (a0->f_20 | 4);
    if ((a0->f_20 & 128) == 0) goto L_a1fb04;
    a0->f_20 = (a0->f_20 | 16);
    goto L_a1fb04;
L_a1fa8c:;
    a0->f_20 = (a0->f_20 | 24);
    goto L_a1fb04;
L_a1faac:;
    a0->f_20 = (a0->f_20 & -25);
    a0->f_20 = (a0->f_20 | 8);
    a0->f_20 = (a0->f_20 | 4);
L_a1fb04:;
    if ((a0->f_20 & 24) == 24) goto L_a1fb30;
    return a0->f_20;
L_a1fb30:;
    if ((a0->f_20 & 64) == 0) goto L_a1fb5c;
    return a0->f_20;
L_a1fb5c:;
    l116 = stub_00a1f7b0(a0->f_8);
    if ((l116 & 24) == 24) goto L_a1fbf0;
    a0->f_20 = (a0->f_20 & -25);
    a0->f_20 = (a0->f_20 | (l116 & 280));
    a0->f_20 = (a0->f_20 | 4);
L_a1fbf0:;
    return a0->f_20;
}
