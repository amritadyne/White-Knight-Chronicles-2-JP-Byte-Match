typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_12;
};
void fn_00a25fa8(u32, u32, u32);
void fn_00a25fd8(void*, u32, int);
void fn_00a25a28(struct S0* a0)
{
    struct L112 {     u32 f_0;     u32 f_4;     u32 f_8;     u32 f_12; } l112;
    __builtin_memset(a0, 0, 16);
    __builtin_memcpy(&l112, a0, 16);
    fn_00a25fa8((u32)(a0), (u32)(a0), (u32)(16));
    fn_00a25fd8(a0, (u32)(&l112), 16);
}
