typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a267d0(void*, u32, u32);
void fn_00a28a34(void*, void*, u32, u32);
void fn_00a2123c(u32 a0, u32 a1, u32 a2, u32 a3)
{
    struct { u32 w[128]; } l116;
    struct { u32 w[131]; } l628;
    u32 l112;
    l112 = ((a3 + 7) >> 3);
    fn_00a28a34(&l116, &l628, a2, a3);
    fn_00a267d0(&l116, a0, l112);
    fn_00a267d0(&l628, a1, l112);
}
