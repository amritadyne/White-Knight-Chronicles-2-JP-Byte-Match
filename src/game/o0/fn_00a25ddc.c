typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct W16 { u32 w[4]; };
void fn_00a25fa8(u32, u32, u32);
void fn_00a25fd8(void*, u32, int);
void fn_00a262b0(void*, void*, int);
void fn_00a25ddc(u32* a0, u32 a1, struct S2* a2)
{
    struct L116 {     u8 f_0;     u8 f_1;     u8 f_2;     u8 f_3; } l116;
    struct W16 l120;
    u32* l112;
    l112 = a0;
    __builtin_memcpy(a2, l112, 16);
    l116.f_0 = a1;
    l116.f_1 = (a1 >> 8);
    l116.f_2 = (a1 >> 16);
    l116.f_3 = (a1 >> 24);
    fn_00a25fa8((u32)(a2), (u32)(a2), (u32)(16));
    fn_00a262b0(a2, &l116, 4);
    l120 = *(struct W16*)a2;
    fn_00a25fa8(&l120, &l120, 16);
    fn_00a25fd8(a2, (u32)(&l120), 16);
}
