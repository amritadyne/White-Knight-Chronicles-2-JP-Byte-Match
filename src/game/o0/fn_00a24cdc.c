typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S1;
struct S1 {
    char _p0[16];
    u32 f_16;
    u32 f_20;
};
extern char G10608[];
void fn_00a24e48(u32, void*, int);
void* memset(void*, int, unsigned int);
void stub_00a24908(void* p0, void* p1, u32 p2) { }
void fn_00a24cdc(u32 a0, struct S1* a1)
{
    struct { u32 w[2]; } l120;
    struct L128 {     u32 f_0;     u32 f_4;     char _p8[8];     u32 f_16;     char _p20[12]; } l128;
    u32 l116;
    u32 l112;
    l128.f_0 = a1->f_16;
    l128.f_4 = a1->f_20;
    l116 = (l128.f_0 & 63);
    if (l116 > 55) goto L_a24d48;
    l128.f_16 = (56 - l116);
    goto L_a24d54;
L_a24d48:;
    l128.f_16 = (120 - l116);
L_a24d54:;
    l112 = l128.f_16;
    stub_00a24908(a1, G10608, l112);
    l128.f_4 = ((l128.f_4 << 3) + (l128.f_0 >> 29));
    l128.f_0 = (l128.f_0 << 3);
    fn_00a24e48((u32)(&l120), &l128, 8);
    stub_00a24908(a1, &l120, 8);
    fn_00a24e48(a0, (u8*)(a1), 16);
    memset(a1, 0, 96);
}
