typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    char _p0[16];
    u32 f_16;
};
extern char G10612[];
void* memset(void*, int, unsigned int);
void stub_00a23368(void* p0, void* p1, u32 p2) { }
void stub_00a24478(void* p0, void* p1, int p2) { }
void fn_00a23578(struct S0* a0, void* a1)
{
    struct L120 {     u8 f_0;     char _p1[7];     u32 f_8;     char _p12[12]; } l120;
    u32 l116;
    u32 l112;
    stub_00a24478(&l120, &a0->f_16, 8);
    l116 = ((a0->f_16 >> 3) & 63);
    if (l116 > 55) goto L_a235f4;
    l120.f_8 = (56 - l116);
    goto L_a23600;
L_a235f4:;
    l120.f_8 = (120 - l116);
L_a23600:;
    l112 = l120.f_8;
    stub_00a23368(a0, G10612, l112);
    stub_00a23368(a0, &l120, 8);
    stub_00a24478(a1, (u8*)(a0), 16);
    memset(a0, 0, 88);
}
