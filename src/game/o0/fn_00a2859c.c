typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
typedef void (*FN16)(void);
struct S2;
struct S3;
struct S2 {
    u32 f_0[1];
};
struct S3 {
    u32 f_0;
};
struct SG10604 {
    FN16 f_0;
};
extern struct SG10604 G10604;
void fn_00a2900c(void*, void*);
void fn_00a293b0(void*, u32);
u32 fn_00a294b0(void*);
void fn_00a296b8(void*, void*, void*, void*, u32);
void* memcpy(void*, const void*, unsigned int);
void stub_00a26900(void* p0, int p1) { }
u32 stub_00a26974(void* p0) { return 0; }
u32 stub_00a269d4(void* p0) { return 0; }
void stub_00a278dc(void* p0, void* p1, void* p2, void* p3) { }
void fn_00a2859c(void* a0, void* a1, struct S2* a2, struct S3* a3)
{
    struct { u32 w[128]; } l140;
    struct { u32 w[129]; } l652;
    u32 l136;
    int l132;
    u32 l128;
    u32 l124;
    u32 l120;
    u32 l116;
    u32 l112;
    l128 = 1;
    l124 = fn_00a294b0(a3);
    l120 = fn_00a294b0(a2);
    l116 = 512;
    if (stub_00a269d4(a3) == 0) goto L_a2866c;
    memcpy(a0, a3, l116);
    goto L_a28a1c;
L_a2866c:;
    if (stub_00a26974(a3) == 0) goto L_a286c0;
    stub_00a278dc(a0, a1, a2, a3);
    goto L_a28a1c;
L_a286c0:;
    l112 = a3->f_0;
    l112 = (l112 + (((l112 + 2) & 4) << 1));
    l112 = (l112 * (2 - (a3->f_0 * l112)));
    l112 = (l112 * (2 - (a3->f_0 * l112)));
    l112 = (l112 * (2 - (a3->f_0 * l112)));
    l112 = -(l112);
    memcpy(&l140, a1, l116);
    fn_00a293b0(&l140, l124);
    fn_00a2900c(&l140, a3);
    if (l120 != 0) goto L_a287fc;
    stub_00a26900(a0, 1);
    goto L_a28a1c;
L_a287fc:;
    memcpy(&l652, &l140, l116);
    l120 = (l120 + -1);
    l128 = (1 << (l120 & 31));
    l136 = l120;
    l132 = (l120 >> 5);
    goto L_a28984;
L_a28868:;
    l128 = (l128 >> 1);
    if (l128 != 0) goto L_a28894;
    l128 = 0x80000000;
    l132 = (l132 + -1);
L_a28894:;
    fn_00a296b8(&l652, &l652, &l652, a3, l112);
    if ((a2->f_0[l132] & l128) == 0) goto L_a28944;
    fn_00a296b8(&l652, &l652, &l140, a3, l112);
L_a28944:;
    if (G10604.f_0 == 0) goto L_a28978;
    G10604.f_0();
L_a28978:;
    l136 = (l136 + -1);
L_a28984:;
    if (l136 != 0) goto L_a28868;
    stub_00a26900(&l140, 1);
    fn_00a296b8(&l652, &l652, &l140, a3, l112);
    memcpy(a0, &l652, l116);
L_a28a1c:;
}
