typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S1;
struct S3;
struct S1 {
    struct S3* f_0;
};
struct S3 {
    char _p0[4];
    struct S3* f_4;
    char _p8[8];
    u32 f_16;
};
struct SG10724 {
    struct S1* f_0;
};
extern struct SG10724 G10724;
void stub_00a1a1ac(u32 p0) { }
void fn_00a1a42c(u32 a0)
{
    u32 l116;
    struct S3* l112;
    l112 = G10724.f_0->f_0;
    goto L_a1a4e4;
L_a1a460:;
    l116 = l112->f_16;
    if (((a0 ^ l116) & 0xc0000000) != 0) goto L_a1a4b0;
    stub_00a1a1ac(l116);
    l112 = G10724.f_0->f_0;
    goto L_a1a4e4;
L_a1a4b0:;
    l112 = l112->f_4;
    if (G10724.f_0->f_0 != l112) goto L_a1a4e4;
    l112 = 0;
L_a1a4e4:;
    if (l112 != 0) goto L_a1a460;
}
