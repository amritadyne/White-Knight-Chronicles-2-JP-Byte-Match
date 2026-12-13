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
    u32 f_24;
    u32 f_28;
    u32 f_32;
    u32 f_36;
    u32 f_40;
    u32 f_44;
    u32 f_48;
};
void fn_00a22a54(struct S0* a0)
{
    __builtin_memset(a0, 0, 52);
}
