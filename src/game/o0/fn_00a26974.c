typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    u32 f_0;
};
u32 fn_00a26974(struct S0* a0)
{
    return (((a0->f_0 & 1)) ? 0 : 1);
}
