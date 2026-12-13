typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a2900c(u32, u32);
void fn_00a29508(u32, u32, u32);
void fn_00a28f74(u32 a0, u32 a1, u32 a2, u32 a3)
{
    fn_00a29508(a0, a1, a2);
    fn_00a2900c(a0, a3);
}
