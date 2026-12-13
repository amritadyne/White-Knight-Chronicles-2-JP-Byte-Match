typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_12;
};
void fn_00a25fa8(u32, void*, int);
void fn_00a25af8(struct S0* a0, u32 a1)
{
    struct L112 {     u32 f_0;     u32 f_4;     u32 f_8;     u32 f_12; } l112;
    l112.f_12 = (((a0->f_0 ^ a0->f_4) ^ a0->f_8) ^ a0->f_12);
    l112.f_0 = (l112.f_12 ^ a0->f_0);
    l112.f_4 = (l112.f_12 ^ a0->f_4);
    l112.f_8 = (l112.f_12 ^ a0->f_8);
    l112.f_12 = (l112.f_12 ^ a0->f_12);
    fn_00a25fa8(a1, &l112, 16);
}
