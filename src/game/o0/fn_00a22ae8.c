typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    char _p0[32];
    u8 f_32;
    char _p33[15];
    u32 f_48;
};
void* memcpy(void*, const void*, unsigned int);
void stub_00a22e40(void* p0, void* p1) { }
void fn_00a22ae8(struct S0* a0, void* a1, u32 a2)
{
    u32 l120;
    u32 l116;
    u32 l112;
    l116 = a0->f_48;
    a0->f_48 = ((l116 + a2) & 15);
    l112 = (16 - l116);
    if (a2 < l112) goto L_a22c18;
    memcpy((&a0->f_32 + l116), a1, l112);
    stub_00a22e40(a0, &a0->f_32);
    l120 = l112;
    goto L_a22bf8;
L_a22bc8:;
    stub_00a22e40(a0, (l120 + a1));
    l120 = (l120 + 16);
L_a22bf8:;
    if ((l120 + 15) < a2) goto L_a22bc8;
    l116 = 0;
    goto L_a22c20;
L_a22c18:;
    l120 = 0;
L_a22c20:;
    memcpy((&a0->f_32 + l116), (l120 + a1), (a2 - l120));
}
