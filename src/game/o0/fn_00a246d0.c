typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a2486c(void*);
void fn_00a24908(void*, u32, u32);
void fn_00a24cdc(u32, void*);
void fn_00a246d0(u32 a0, u32 a1, u32 a2)
{
    struct { u32 w[24]; } l112;
    fn_00a2486c(&l112);
    fn_00a24908(&l112, a0, a1);
    fn_00a24cdc(a2, &l112);
}
