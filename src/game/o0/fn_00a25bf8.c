typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a262b0(void*, u32, u32);
void stub_00a25a28(void* p0) { }
u32 fn_00a25bf8(u32 a0, u32 a1)
{
    struct L112 {     u32 f_0;     u32 f_4;     u32 f_8;     u32 f_12; } l112;
    stub_00a25a28(&l112);
    fn_00a262b0(&l112, a0, a1);
    return (((l112.f_0 + l112.f_4) + l112.f_8) + l112.f_12);
}
