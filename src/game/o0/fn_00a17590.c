typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_12;
};
u32 fn_00a17590(struct S0* a0)
{
    if (a0 != 0) goto L_a175bc;
    return 3;
L_a175bc:;
    __builtin_memset(a0, 0, 16);
    return 0;
}
