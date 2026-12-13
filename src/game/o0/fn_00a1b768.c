typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    char _p0[16];
    u32 f_16;
    char _p20[20];
    u32 f_40;
    char _p44[4];
    u32 f_48;
};
void fn_00a20170(u32, u32, u32);
void fn_00a20250(u32, u32, u32);
u32 fn_00a25bf8(u32, u32);
void fn_00a25ddc(u32, u32, void*);
void fn_00a25fd8(void*, u32, u32);
u32 stub_00a179c4(u32 p0) { return 0; }
u32 stub_00a17e98(u32 p0, u32 p1) { return 0; }
u32 fn_00a1b768(struct S0* a0, u32 a1, u32 a2, u32 a3)
{
    struct { u32 w[5]; } l124;
    u32 l120;
    u32 l116;
    u32 l112;
    l116 = 0;
    l112 = 0;
    if (a0 != 0) goto L_a1b7c4;
    return 0;
L_a1b7c4:;
    if (a3 == 0) goto L_a1b87c;
    if (a2 == 0) goto L_a1b87c;
    switch (a1) {
    case 1024: goto L_a1b83c;
    case 1536: goto L_a1b83c;
    case 1: goto L_a1b80c;
    default: goto L_a1b86c;
    }
L_a1b80c:;
    l112 = stub_00a17e98(a2, a3);
    a1 = 1;
    goto L_a1b86c;
L_a1b83c:;
    l112 = fn_00a25bf8(a2, a3);
    a1 = 1024;
L_a1b86c:;
    l112 = (l112 & 536870911);
    goto L_a1b88c;
L_a1b87c:;
    a3 = 0;
    l112 = 0;
L_a1b88c:;
    l120 = a0->f_16;
    if (stub_00a179c4(a0->f_48) != 0) goto L_a1b9bc;
    l116 = ((l112 & 536870911) | 536870912);
    if (a3 == 0) goto L_a1b9bc;
    if (a1 != 1) goto L_a1b95c;
    fn_00a20170(a0->f_40, a0->f_48, l116);
    fn_00a20250(a0->f_40, a2, a3);
    goto L_a1b9bc;
L_a1b95c:;
    fn_00a25ddc(a0->f_48, l116, &l124);
    fn_00a25fd8(&l124, a2, a3);
L_a1b9bc:;
    return l116;
}
