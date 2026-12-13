typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a25a28(void*);
void fn_00a25af8(void*, u32);
void fn_00a262b0(void*, u32, u32);
void fn_00a17f98(u32 a0, u32 a1, u32 a2)
{
    struct { u32 w[4]; } l112;
    fn_00a25a28(&l112);
    fn_00a262b0(&l112, a0, a1);
    fn_00a25af8(&l112, a2);
}
