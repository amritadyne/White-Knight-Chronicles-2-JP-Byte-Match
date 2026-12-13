typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
u32 fn_00bcdc70(void*, void*, void*);
u32 fn_00a1ccd0(u32 a0, u32 a1)
{
    return fn_00bcdc70((void*)(a0), (void*)(a1), (void*)(16));
}
