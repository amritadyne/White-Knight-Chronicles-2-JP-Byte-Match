typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a21328(void*);
void fn_00a213a4(void*, u32, u32);
void fn_00a21830(void*, u32, u32);
void fn_00a180c4(u32 a0, u32 a1, u32 a2, u32 a3)
{
    struct { u32 w[24]; } l112;
    fn_00a21328(&l112);
    fn_00a213a4(&l112, a0, a1);
    fn_00a21830(&l112, a2, a3);
}
