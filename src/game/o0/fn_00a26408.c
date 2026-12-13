typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct SG10604 {
    u32 f_0;
};
extern struct SG10604 G10604;
u32 fn_00a26408(u32 a0)
{
    u32 l48;
    l48 = G10604.f_0;
    G10604.f_0 = a0;
    return l48;
}
