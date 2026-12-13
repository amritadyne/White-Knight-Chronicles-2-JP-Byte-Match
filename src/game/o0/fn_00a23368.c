typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    char _p0[16];
    u32 f_16;
    u32 f_20;
    u8 f_24;
};
void* memcpy(void*, const void*, unsigned int);
void stub_00a236a8(void* p0, void* p1) { }
void fn_00a23368(struct S0* a0, void* a1, u32 a2)
{
    u32 l120;
    u32 l116;
    u32 l112;
    l116 = ((a0->f_16 >> 3) & 63);
    a0->f_16 = (a0->f_16 + (a2 << 3));
    if (a0->f_16 >= (a2 << 3)) goto L_a23408;
    a0->f_20 = (a0->f_20 + 1);
L_a23408:;
    a0->f_20 = (a0->f_20 + (a2 >> 29));
    l112 = (64 - l116);
    if (a2 < l112) goto L_a23504;
    memcpy((&a0->f_24 + l116), a1, l112);
    stub_00a236a8(a0, &a0->f_24);
    l120 = l112;
    goto L_a234e4;
L_a234b4:;
    stub_00a236a8(a0, (l120 + a1));
    l120 = (l120 + 64);
L_a234e4:;
    if ((l120 + 63) < a2) goto L_a234b4;
    l116 = 0;
    goto L_a2350c;
L_a23504:;
    l120 = 0;
L_a2350c:;
    memcpy((&a0->f_24 + l116), (l120 + a1), (a2 - l120));
}
