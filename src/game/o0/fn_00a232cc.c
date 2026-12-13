typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_12;
    u32 f_16;
    u32 f_20;
};
void fn_00a232cc(struct S0* a0)
{
    a0->f_20 = 0;
    a0->f_16 = a0->f_20;
    a0->f_0 = 1732584193;
    a0->f_4 = 0xefcdab89;
    a0->f_8 = 0x98badcfe;
    a0->f_12 = 271733878;
}
