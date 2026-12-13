typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
u32 fn_00bcdc70(u32, u32, int);
u32 fn_00a1ccd0(void* a0, void* a1)
{
    return fn_00bcdc70(a0, a1, 16);
}
