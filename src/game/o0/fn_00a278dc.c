typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S2;
struct S2 {
    u32 f_0[1];
};
void fn_00a28f74(void*, void*, u32, void*);
void fn_00a2900c(void*, void*);
void fn_00a29328(void*, u32);
void fn_00a293b0(void*, u32);
void fn_00a29470(void*, void*);
u32 fn_00a294b0(void*);
void fn_00a29508(void*, void*, void*);
void* memcpy(void*, const void*, unsigned int);
void stub_00a26900(void* p0, int p1) { }
u32 stub_00a269d4(void* p0) { return 0; }
void stub_00a26d94(void* p0, int p1) { }
void stub_00a2713c(void* p0, u32 p1, void* p2) { }
void stub_00a274c0(void* p0, void* p1, void* p2, void* p3) { }
void fn_00a278dc(void* a0, u32 a1, struct S2* a2, void* a3)
{
    struct { u32 w[128]; } l136;
    struct { u32 w[128]; } l648;
    struct { u32 w[130]; } l1160;
    u32 l132;
    int l128;
    u32 l124;
    u32 l120;
    u32 l116;
    u32 l112;
    l124 = 1;
    l120 = fn_00a294b0(a2);
    l116 = fn_00a294b0(a3);
    l112 = 512;
    if (stub_00a269d4(a3) == 0) goto L_a279ac;
    memcpy(a0, a3, l112);
    goto L_a27cd8;
L_a279ac:;
    stub_00a26900(&l648, 1);
    fn_00a293b0(&l648, l116);
    fn_00a293b0(&l648, l116);
    fn_00a29470(&l648, a3);
    stub_00a274c0(&l648, a3, &l648, &l136);
    stub_00a26d94(&l648, 1);
    stub_00a2713c(&l136, a1, a3);
    l120 = (l120 + -1);
    l124 = (1 << (l120 & 31));
    l132 = l120;
    l128 = (l120 >> 5);
    goto L_a27c98;
L_a27ac8:;
    l124 = (l124 >> 1);
    if (l124 != 0) goto L_a27af4;
    l124 = 0x80000000;
    l128 = (l128 + -1);
L_a27af4:;
    fn_00a29508(&l1160, &l136, &l136);
    memcpy(&l136, &l1160, l112);
    fn_00a29328(&l1160, l116);
    fn_00a29508(&l1160, &l1160, &l648);
    fn_00a29328(&l1160, l116);
    fn_00a29508(&l1160, &l1160, a3);
    fn_00a29470(&l136, &l1160);
    fn_00a2900c(&l136, a3);
    if ((a2->f_0[l128] & l124) == 0) goto L_a27c8c;
    fn_00a28f74(&l136, &l136, a1, a3);
L_a27c8c:;
    l132 = (l132 + -1);
L_a27c98:;
    if (l132 != 0) goto L_a27ac8;
    memcpy(a0, &l136, l112);
L_a27cd8:;
}
