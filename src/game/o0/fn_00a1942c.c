typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S2;
struct S2 {
    u8 f_0[1];
};
u32 stub_00a179c4(void* p0) { return 0; }
u32 stub_00a192c4(u32 p0, u32 p1, void* p2) { return 0; }
int fn_00a1942c(u32 a0, u32 a1, struct S2* a2)
{
    struct { u8 a[76]; } l116;
    int l112;
    if (stub_00a179c4(a2) == 0) goto L_a19480;
    return -1;
L_a19480:;
    if (stub_00a192c4(a0, a1, &l116.a[0]) == 0) goto L_a194c0;
    return 1;
L_a194c0:;
    l112 = 64;
    goto L_a19554;
L_a194cc:;
    if (a2->f_0[l112] <= l116.a[l112]) goto L_a19510;
    return 1;
L_a19510:;
    if (a2->f_0[l112] >= l116.a[l112]) goto L_a19554;
    return -1;
L_a19554:;
    if ((l112-- > 0)) goto L_a194cc;
    return 0;
}
