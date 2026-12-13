typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct W16 { u32 w[4]; };
void fn_00a25fa8(u32, u32, u32);
void fn_00a25fd8(void*, u32, int);
void fn_00a25c94(u32* a0, struct S1* a1)
{
    struct W16 l116;
    u32* l112;
    l112 = a0;
    __builtin_memcpy(a1, l112, 16);
    l116 = *(struct W16*)a1;
    fn_00a25fa8((u32)(a1), (u32)(a1), (u32)(16));
    fn_00a25fd8(a1, (u32)(&l116), 16);
}
