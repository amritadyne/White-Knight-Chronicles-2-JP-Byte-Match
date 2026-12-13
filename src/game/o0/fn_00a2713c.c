typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a2900c(void*, u32);
void* memcpy(void*, const void*, unsigned int);
void fn_00a2713c(void* a0, void* a1, u32 a2)
{
    struct { u32 w[131]; } l116;
    u32 l112;
    l112 = 512;
    memcpy(&l116, a1, l112);
    fn_00a2900c(&l116, a2);
    memcpy(a0, &l116, l112);
}
