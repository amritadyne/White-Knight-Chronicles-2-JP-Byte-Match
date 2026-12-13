typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a28a34(void*, void*, int, int);
void* memcpy(void*, const void*, unsigned int);
void fn_00a20c9c(void* a0, void* a1)
{
    struct { u32 w[128]; } l116;
    struct { u32 w[131]; } l628;
    u32 l112;
    l112 = 64;
    fn_00a28a34(&l116, &l628, 17, 512);
    memcpy(a0, &l116, l112);
    memcpy(a1, &l628, l112);
}
