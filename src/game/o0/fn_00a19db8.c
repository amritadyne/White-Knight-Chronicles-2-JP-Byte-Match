typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S6;
struct S6 {
    char _p0[12];
    u32 f_12;
    char _p16[12];
    u32 f_28;
};
void fn_00a209c8(u32, u32, u32, u32, int);
void fn_00a20d70(u32, u32);
u32 fn_00a25bf8(u32, int);
u32 fn_00a3ee88(u32);
u32 fn_00a3eed0(u32);
u32 stub_00a179c4(u32 p0) { return 0; }
struct S6* stub_00a17d14(u32 p0, u32 p1) { return 0; }
u32 stub_00a17e98(u32 p0, int p1) { return 0; }
void stub_00a180c4(u32 p0, int p1, u32 p2, int p3) { }
u32 fn_00a19db8(u32 a0, u32 a1, u32 a2, void* a3, u32 a4)
{
    u32 l120;
    struct S6* l116;
    u32 l112;
    l120 = 0;
    l116 = 0;
    if (a3 == 0) goto L_a19e60;
    if (a4 == 0) goto L_a19e60;
    if (fn_00a3ee88(a3) != 0) goto L_a19e60;
    if (fn_00a3ee88((a3 + 64)) == 0) goto L_a19e6c;
L_a19e60:;
    return -1;
L_a19e6c:;
    l120 = fn_00a3eed0(a0);
    if (l120 != 0) goto L_a19ea0;
    return -1;
L_a19ea0:;
    l116 = stub_00a17d14(l120, a1);
    if (l116 != 0) goto L_a19edc;
    return -1;
L_a19edc:;
    if (stub_00a179c4(l116->f_28) == 0) goto L_a19f20;
    if ((a2 & 0xe0000000) == 0x80000000) goto L_a19f54;
    return -1;
L_a19f20:;
    stub_00a180c4(l116->f_28, 4, a4, 64);
    a2 = 0;
L_a19f54:;
    fn_00a209c8(a3, (a3 + 64), a4, a4, 64);
    if (a2 != 0) goto L_a19fac;
    return 0;
L_a19fac:;
    if (l116->f_12 != 1) goto L_a19fe0;
    l112 = stub_00a17e98(a4, 64);
    goto L_a1a000;
L_a19fe0:;
    l112 = fn_00a25bf8(a4, 64);
L_a1a000:;
    l112 = ((l112 & 536870911) | (a2 & 0xe0000000));
    if (a2 == l112) goto L_a1a0d0;
    fn_00a20d70(a4, a3);
    if (l116->f_12 != 1) goto L_a1a07c;
    l112 = stub_00a17e98(a4, 64);
    goto L_a1a09c;
L_a1a07c:;
    l112 = fn_00a25bf8(a4, 64);
L_a1a09c:;
    l112 = ((l112 & 536870911) | (a2 & 0xe0000000));
    if (a2 == l112) goto L_a1a0d0;
    return -2;
L_a1a0d0:;
    return 0;
}
